"""Opt-in managed SSH workspace. No interactive shell on an enrolled connection."""
from __future__ import annotations

import asyncio
import base64
import hashlib
import json
import os
import re
import secrets
import sys
import time
from dataclasses import dataclass
from pathlib import Path

from . import kube

READ = frozenset(("hostname", "hostname -f", "uptime", "date -u", "df -h", "free -m", "whoami", "id", "uname -a"))
LABEL = r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,62}"
RESOURCE = r"[a-z0-9](?:[-a-z0-9.]{0,251}[a-z0-9])?"
SERVICE = r"systemctl (restart|reload) ([a-zA-Z0-9][a-zA-Z0-9_.@-]{0,119}\.service)"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def valid(pattern, value):
    return isinstance(value, str) and re.fullmatch(pattern, value) is not None


@dataclass(frozen=True)
class Target:
    site: str
    environment: str
    host: str
    port: int
    user: str
    pins: tuple
    services: tuple
    cluster: dict | None

    def public(self):
        return dict(site=self.site, environment=self.environment, host=self.host, port=self.port, user=self.user)


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "Duplicate policy field.")
        result[key] = value
    return result


class Inventory:
    def __init__(self, root):
        configured = getattr(sys, "dvsynq_machine_policy", None) or os.environ.get("DVSYNQ_SITE_POLICY")
        self.path = Path(configured) if configured else Path(root) / "site-policy.json"
        self.entries = {}
        self.managed = False
        self.error = ""
        try:
            self.raw = self.path.read_bytes()
        except FileNotFoundError:
            if configured:
                self.managed = True
                self.error = "Mandatory site policy missing. Access locked."
            return
        except OSError:
            self.managed = True
            self.error = "Cannot read site-policy.json. Access locked."
            return
        self.managed = True
        try:
            data = json.loads(self.raw, object_pairs_hook=unique_fields)
            require(type(data["version"]) is int and data["version"] == 1 and isinstance(data["targets"], list) and data["targets"], "invalid inventory")
            endpoints = {}
            for row in data["targets"]:
                require(isinstance(row["pins"], list) and isinstance(row.get("services", []), list), "Invalid lists.")
                t = Target(row["site"], row["environment"], row["host"].lower(), row["port"], row["user"],
                           tuple(row["pins"]), tuple(row.get("services", [])), row.get("cluster"))
                key = (t.host, t.port, t.user)
                require(key not in self.entries and valid(LABEL, t.site) and valid(LABEL, t.user)
                        and valid(r"[a-z0-9][a-z0-9.:-]{0,252}", t.host)
                        and type(t.port) is int and 0 < t.port < 65536
                        and t.environment in ("PROD", "DR", "UAT", "MODEL", "LAB")
                        and 1 <= len(t.pins) <= 2 and all(valid(r"SHA256:[A-Za-z0-9+/]{43}", p) for p in t.pins)
                        and all(valid(SERVICE, "systemctl restart " + s) for s in t.services), "invalid target")
                c = t.cluster
                if c is not None:
                    require(valid(r"[A-Za-z0-9][A-Za-z0-9_.:@/-]{0,252}", c["context"])
                            and valid(r"https://[a-zA-Z0-9.:-]+", c["server"]) and valid(LABEL, c["uid"])
                            and isinstance(c["namespaces"], list) and c["namespaces"]
                            and all(valid(RESOURCE, n) for n in c["namespaces"]), "invalid cluster")
                endpoint = (t.host, t.port)
                site = (t.site, t.environment, frozenset(t.pins))
                require(endpoints.setdefault(endpoint, site) == site, "Inconsistent endpoint mapping.")
                self.entries[key] = t
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            self.entries.clear()
            self.error = "Invalid site-policy.json. All managed connections are locked."

    def identity(self):
        if not self.managed:
            return "unmanaged"
        self.check()
        return hashlib.sha256(self.raw).hexdigest()

    def check(self):
        require(not self.error, self.error)
        require(self.path.read_bytes() == self.raw, "Site policy changed. Restart and verify the new inventory.")

    def resolve(self, s):
        if not self.managed:
            return None
        self.check()
        require(s.get("protocol", "ssh") == "ssh", "Managed workspaces only allow enrolled SSH connections.")
        t = self.entries.get((s["host"].lower(), int(s.get("port") or 22), s.get("username")))
        require(t, "Host, port or user is not enrolled in site-policy.json.")
        require((s.get("proxy") or {}).get("type") in (None, "", "none")
                and not any(s.get(k) for k in ("jump_session", "jump", "connect_first", "tunnels", "startup_commands", "logon_actions")),
                "Use a direct managed connection without tunnels or login automation.")
        return t


def fingerprint(key):
    return "SHA256:" + base64.b64encode(hashlib.sha256(key.asbytes()).digest()).decode().rstrip("=")


class PinnedKey:
    def __init__(self, target):
        self.target = target

    def missing_host_key(self, client, hostname, key):
        pin = fingerprint(key)
        require(pin in self.target.pins, f"Unapproved SSH key for {self.target.site}. Observed {pin}. Verify out of band.")
        client.verified_pin = pin


def plan(t, command, action):
    """Only construct commands from exact templates. Never infer safety from a prefix."""
    if action is None:
        if isinstance(command, str) and command in READ:
            return command, False, []
        match = re.fullmatch(SERVICE, command or "")
        require(match and match[2] in t.services, "Blocked. Use an approved diagnostic or enrolled service operation.")
        return command, True, []
    c = t.cluster
    require(c and action.get("context") == c["context"], "Kubernetes context does not match this site.")
    ns, op = action.get("namespace"), action.get("action")
    require(ns in c["namespaces"], "Namespace is not enrolled at this site.")
    require(op in ("pods", "deploy", "svc", "pvc", "logs", "describe", "events", "rollout_restart", "scale"),
            "Managed Kube supports scoped diagnostics, rollout restart and scale. Deletion is blocked.")
    pod, dep = action.get("pod", ""), action.get("deploy", "")
    replicas = action.get("replicas")
    if op == "scale":
        require(type(replicas) is int and 1 <= replicas <= 100, "Choose 1–100 replicas.")
    else:
        replicas = None
    if op in kube.NEEDS_POD:
        require(valid(RESOURCE, pod), "Invalid pod name.")
    if op in kube.NEEDS_DEPLOY:
        require(valid(RESOURCE, dep), "Invalid deployment name.")
    cmd = kube.command(op, ns, c["context"], pod, dep, replicas)
    k = kube.base(c["context"])
    checks = [(k + " config view --minify -o jsonpath='{.clusters[0].cluster.server}'", c["server"]),
              (k + " get namespace kube-system -o jsonpath='{.metadata.uid}'", c["uid"])]
    write = op in kube.WRITE_ACTIONS
    if write:
        permission = "update deployments --subresource=scale" if op == "scale" else "patch deployments"
        checks.append((f"{k} -n {ns} auth can-i {permission}", "yes"))
        checks.append((f"{k} -n {ns} get deployment {dep} -o name", "deployment.apps/" + dep))
        if op == "scale":
            checks.append((cmd + " --dry-run=server", None))
    return cmd, write, checks


class Controller:
    """One short-lived plan per request. The browser never supplies executable text at dispatch."""
    def __init__(self, tabs, clock=time.monotonic, journal=None):
        self.journal = journal
        self.tabs, self.clock = tabs, clock
        self.plans = {}
        self.locks = {}
        self.busy = set()

    def log(self, event, **fields):
        if self.journal:
            self.journal.record(event, **fields)

    def stop(self):
        self.plans.clear()
        self.locks.clear()
        self.log("stop")

    def _resolve(self, ids, connections):
        self.tabs.store.inventory.check()
        tabs = self.tabs.resolve_route(ids, connections)
        require(all(t.target and t.transport.verified_pin in t.target.pins for t in tabs), "Unverified recipient.")
        require(len({(t.target.site, t.target.environment) for t in tabs}) == 1, "Cross-site or mixed-environment dispatch blocked.")
        require(len({(t.target.host, t.target.port) for t in tabs}) == len(tabs), "Duplicate host in this selection.")
        return tabs

    def prepare(self, b):
        try:
            return self._prepare(b)
        except (ValueError, KeyError, TypeError):
            self.log("denied")
            raise

    def _prepare(self, b):
        ids, conns = b["tabs"], b["connections"]
        tabs = self._resolve(ids, conns)
        require(len(ids) <= 100, "Limit a rollout to 100 hosts.")
        actions = [plan(t.target, b.get("command"), b.get("kube")) for t in tabs]
        cmd, write, _ = actions[0]
        require(all(a == actions[0] for a in actions), "Inconsistent target policies.")
        now = self.clock()
        self.plans = {k: v for k, v in self.plans.items() if now < v["expires"]}
        require(len(self.plans) < 64, "Too many pending reviews.")
        hosts = {(t.target.host, t.target.port) for t in tabs}
        require(not any(hosts & p["hosts"] for p in self.plans.values()), "A host already has a pending review. Finish or stop it first.")
        key = secrets.token_urlsafe(24)
        phrase = f"{tabs[0].target.environment} {tabs[0].target.site}" if write else ""
        review = secrets.token_hex(12)
        self.log("review", review=review, targets=[t.target.public() for t in tabs],
                 operation=cmd.split()[0], change=write, command_sha256=hashlib.sha256(cmd.encode()).hexdigest())
        self.plans[key] = dict(review=review, hosts=hosts, ids=list(ids), conns=dict(conns), actions=actions, expires=now + 60,
                               phrase=phrase, index=0, running=False, transports=[t.transport for t in tabs])
        return dict(id=key, command=cmd, phrase=phrase, targets=[dict(t.target.public(), tab=t.id,
                    pin=t.transport.verified_pin) for t in tabs], risk="Service change" if write else "Read only",
                    checks=[item[0] for item in actions[0][2]])

    async def step(self, b):
        key = b["id"]
        p = self.plans.get(key)
        require(p and not p["running"] and p["index"] == b.get("index"), "Expired, stopped or duplicate request.")
        index = p["index"]
        count = b.get("count", 1)
        require(type(count) is int and 1 <= count <= 5 and (index or count == 1), "Run one canary first.")
        expected = b.get("expected", "")
        require(isinstance(expected, str) and len(expected) <= 128, "Invalid output condition.")
        p["running"] = True
        rows = []
        done = True
        try:
            for i in range(index, min(index + count, len(p["ids"]))):
                cmd, write, checks = p["actions"][i]

                def verify():
                    require(self.plans.get(key) is p and self.clock() < p["expires"], "Review expired or stopped.")
                    current = self._resolve(p["ids"], p["conns"])
                    require(all(t.transport is tr for t, tr in zip(current, p["transports"])), "Transport replaced.")
                    return current[i]

                t = verify()
                tr = p["transports"][i]
                endpoint = (t.target.host, t.target.port)
                require(endpoint not in self.busy, "Host already processing a request.")
                if write:
                    require(b.get("phrase") == p["phrase"], "Environment and site confirmation required.")
                self.busy.add(endpoint)
                try:
                    async def execute(line, mutating=False):
                        def before_dispatch():
                            verify()
                            if line == cmd:
                                self.log("dispatch", review=p["review"], recipient=i, **t.target.public())
                                verify()
                            if mutating:
                                grant = self.locks.get(t.id)
                                require(grant and grant[0] == t.connection_id and self.clock() < grant[1], "Write approval expired.")

                        verify()
                        return await asyncio.to_thread(tr.checked_exec, line, 30, before_dispatch)

                    for line, required in checks:
                        code, out, err, timeout = await execute(line)
                        require(code == 0 and not timeout and (required is None or out.decode().strip() == required),
                                "Cluster identity, permission or resource check failed.")
                    if write:
                        self.locks[t.id] = (t.connection_id, self.clock() + 30)
                    code, out, err, timeout = await execute(cmd, write)
                    mismatch = bool(expected) and expected.encode() not in out
                    if mismatch:
                        err = b"Expected output missing. Stopping rollout.\n" + err
                    failed = code != 0 or timeout or mismatch or self.plans.get(key) is not p
                    self.log("result", review=p["review"], recipient=i, failed=failed, exit_code=code,
                             timed_out=timeout, mismatch=mismatch)
                    rows.append(dict(id=t.id, host=t.target.host, title=t.title, exit_code=code,
                                     stdout=out[:64000].decode(errors="replace"), stderr=err[:8000].decode(errors="replace"),
                                     timed_out=timeout, error=failed))
                    p["index"] += 1
                    if failed:
                        break
                finally:
                    self.locks.pop(t.id, None)
                    self.busy.discard(endpoint)
            done = rows[-1]["error"] or p["index"] == len(p["ids"])
            return dict(results=rows, done=done, index=p["index"], command=cmd)
        except Exception as exc:
            self.log("interrupted", review=p["review"], recipient=p["index"])
            if not rows:
                raise
            return dict(results=rows, done=True, index=p["index"], command=cmd,
                        reason=f"Stopped at recipient {p['index']+1}. Verify any in-flight action. {exc}")
        finally:
            p["running"] = False
            if done:
                self.plans.pop(key, None)
