"""No production hosts. Only in-memory channels and temporary loopback SSH."""
import asyncio
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from dvsynq.site_guard import Controller, Inventory, PinnedKey, fingerprint, plan


def entry(port=22, host="test.local", pin="SHA256:" + "A"*43):
    return dict(site="ALPHA", environment="PROD", host=host, port=port, user="tester", pins=[pin],
                services=["demo.service"], cluster=dict(context="alpha", server="https://cluster.local:6443",
                                                        uid="uid-1", namespaces=["demo"]))


def policy(path, entries):
    (path / "site-policy.json").write_text(json.dumps(dict(version=1, targets=entries)))


class Channel:
    verified_pin = "SHA256:" + "A"*43
    code = 0
    def __init__(self):
        self.sent = []
        self.reply = []
        self.before = None

    def checked_exec(self, cmd, timeout, verify):
        if self.before:
            self.before()
        verify()
        self.sent.append(cmd)
        return self.code, self.reply.pop(0) if self.reply else b"ok", b"", False


class Routing(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)
        entries = [entry(host=host) for host in ("a", "b", "c")]
        policy(self.path, entries)
        inv = Inventory(self.path)
        self.tabs = {}
        for host in "abc":
            t = inv.entries[(host, 22, "tester")]
            self.tabs[host] = SimpleNamespace(id=host, connection_id=host, title="same", target=t, transport=Channel())
        self.a, self.b, self.c = self.tabs.values()

        def resolve(ids, conns):
            if any(self.tabs[k].connection_id != conns[k] for k in ids):
                raise ValueError("stale")
            return [self.tabs[k] for k in ids]

        self.now = 0
        self.guard = Controller(SimpleNamespace(store=SimpleNamespace(inventory=inv), resolve_route=resolve), lambda: self.now)
        self.body = dict(tabs=list("abc"), connections={k:k for k in "abc"}, command="hostname")

    def prepare(self, **kw):
        result = self.guard.prepare({**self.body, **kw})
        return dict(id=result["id"], index=0)

    async def test_canary_and_stop_on_failure(self):
        b = self.prepare()
        self.assertEqual((await self.guard.step(b))["index"], 1)
        self.assertFalse(self.b.transport.sent)
        self.b.transport.code = 4
        r = await self.guard.step(dict(b, index=1, count=2))
        self.assertTrue(r["done"] and r["results"][0]["error"])
        self.assertFalse(self.c.transport.sent)
        with self.assertRaises(ValueError):
            await self.guard.step(b)

    async def test_duplicate_or_expired(self):
        b = self.prepare()
        await self.guard.step(b)
        with self.assertRaises(ValueError):
            await self.guard.step(b)
        self.now = 61
        with self.assertRaises(ValueError):
            await self.guard.step(dict(b, index=1))
        self.assertFalse(self.b.transport.sent)

    async def test_reconnect_and_emergency_stop(self):
        b = self.prepare()
        self.c.connection_id = "reconnected"
        with self.assertRaises(ValueError):
            await self.guard.step(b)
        self.c.connection_id = "c"
        self.a.transport.before = self.guard.stop
        with self.assertRaises(ValueError):
            await self.guard.step(self.prepare())
        self.assertFalse(self.a.transport.sent)

    async def test_mixed_site_duplicate_and_first_batch(self):
        from dataclasses import replace
        with self.assertRaises(ValueError):
            await self.guard.step(dict(self.prepare(), count=2))
        self.c.target = self.a.target
        with self.assertRaises(ValueError):
            self.prepare()
        self.c.target = replace(self.c.target, host="c", site="BRAVO")
        with self.assertRaises(ValueError):
            self.prepare()

    async def test_explicit_change_and_relock(self):
        cmd = "systemctl restart demo.service"
        with self.assertRaises(ValueError):
            await self.guard.step(dict(self.prepare(command=cmd), phrase="PROD BRAVO"))
        self.assertFalse(self.a.transport.sent)
        await self.guard.step(dict(self.prepare(command=cmd), phrase="PROD ALPHA", command="ignored"))
        self.assertEqual(self.a.transport.sent, [cmd])
        self.assertFalse(self.guard.locks)

    async def test_rejected_inputs(self):
        for cmd in ["hostname; date", "sudo uptime", "kubectl get pods", "systemctl restart other.service", "hostname\n"]:
            with self.assertRaises(ValueError):
                self.prepare(command=cmd)
        for change in [dict(context="beta"),dict(namespace="wrong"),dict(action="delete_pod"),dict(replicas=0)]:
            with self.assertRaises(ValueError):
                plan(self.a.target, "", {**self.kube(), **change})
        self.assertFalse(self.a.transport.sent)

    def kube(self):
        return dict(context="alpha", namespace="demo", action="scale", deploy="web", replicas=2)

    async def test_cluster_identity_permission_and_resource(self):
        good = [b"https://cluster.local:6443", b"uid-1", b"yes", b"deployment.apps/web"]
        for n in range(4):
            self.a.transport.reply = good[:n]+[b"mismatch"]
            with self.assertRaises(ValueError):
                await self.guard.step(dict(self.prepare(kube=self.kube()), phrase="PROD ALPHA"))
            self.assertFalse(any("scale deployment" in s for s in self.a.transport.sent))
        self.a.transport.reply = good[:]
        await self.guard.step(dict(self.prepare(kube=self.kube()), phrase="PROD ALPHA"))
        self.assertEqual(self.a.transport.sent[-2], self.a.transport.sent[-1] + " --dry-run=server")
        self.assertEqual(self.a.transport.sent[-1], "kubectl --context alpha -n demo scale deployment web --replicas=2")

    async def test_kube_preserves_output_condition(self):
        self.a.transport.reply = [b"https://cluster.local:6443", b"uid-1", b"yes", b"deployment.apps/web",
                                  b"dry run", b"unexpected"]
        row = await self.guard.step(dict(self.prepare(kube=self.kube()), phrase="PROD ALPHA", expected="scaled"))
        self.assertTrue(row["done"] and row["results"][0]["error"])
        self.assertFalse(self.b.transport.sent)

    async def test_journal(self):
        from dvsynq.audit import Journal, verify
        journal = self.guard.journal = Journal(self.path)
        with self.assertRaises(ValueError):
            self.prepare(command="secret-input")
        self.a.transport.reply = [b"secret-response"]
        b = self.prepare()
        await self.guard.step(b)
        self.guard.stop()
        data = journal.path.read_bytes()
        self.assertNotIn(b"secret", data)
        self.assertNotIn(b["id"].encode(), data)
        self.assertEqual(verify(journal.path), journal.previous)
        journal.path.write_bytes(data.replace(b"dispatch", b"modified"))
        with self.assertRaises(ValueError):
            Journal(self.path)

    async def test_handoff_requires_the_same_inventory(self):
        from unittest.mock import patch
        from dvsynq.cli import same_site_policy
        with patch("dvsynq.cli._gui_call", return_value=None):
            self.assertFalse(same_site_policy({}, self.path))
        with patch("dvsynq.cli._gui_call", return_value={"policy": "another"}):
            self.assertFalse(same_site_policy({}, self.path))
        with patch("dvsynq.cli._gui_call", return_value={"policy": Inventory(self.path).identity()}):
            self.assertTrue(same_site_policy({}, self.path))

    async def test_duplicate_plan_and_unexpected_output(self):
        b = self.prepare()
        with self.assertRaises(ValueError):
            self.prepare()
        result = await self.guard.step(dict(b, expected="not-present"))
        self.assertTrue(result["done"] and result["results"][0]["error"])
        self.assertFalse(self.b.transport.sent)

    async def test_enforced_machine_policy(self):
        from unittest.mock import patch
        machine = self.path / "machine.json"
        with patch("sys.dvsynq_machine_policy", machine, create=True), patch.dict(
                "os.environ", DVSYNQ_SITE_POLICY=str(self.path / "site-policy.json")):
            locked = Inventory(self.path)
            self.assertTrue(locked.managed and locked.error)
            machine.write_text(json.dumps(dict(version=1, targets=[entry()])))
            self.assertFalse(Inventory(self.path).error)
            machine.write_text('{"version":2,"version":1,"targets":[' + json.dumps(entry()) + ']}')
            self.assertTrue(Inventory(self.path).error)
            other = dict(entry(), user="another", site="OTHER")
            machine.write_text(json.dumps(dict(version=1, targets=[entry(), other])))
            self.assertTrue(Inventory(self.path).error)

    async def test_unenrolled_or_ambiguous_endpoint(self):
        inv = self.guard.tabs.store.inventory
        for changes in [dict(host="unknown"), dict(username="other"), dict(port=2222), dict(protocol="local"),
                        dict(proxy={"type":"cmd"}), dict(startup_commands="date")]:
            with self.assertRaises(ValueError):
                inv.resolve({**dict(host="a", username="tester"), **changes})

    async def test_missing_inventory_or_invalid_pin(self):
        key = SimpleNamespace(asbytes=lambda: b"other")
        with self.assertRaises(ValueError):
            PinnedKey(self.a.target).missing_host_key(SimpleNamespace(), "a", key)
        b = self.prepare()
        policy(self.path, [])
        with self.assertRaises(ValueError):
            await self.guard.step(b)
        self.assertTrue(Inventory(self.path).error)


def test_loopback_managed_ssh(tmp_path):
    from dvsynq.testing import HOST_KEY, TestSSHServer
    from dvsynq.config import Store
    from dvsynq.server import App
    import pytest
    ssh = TestSSHServer()

    async def scenario():
        policy(tmp_path, [entry(ssh.port, "127.0.0.1", fingerprint(HOST_KEY))])
        store = Store(tmp_path)
        core = App(store, cli=True)
        await core.startup()
        try:
            s = store.upsert_session(dict(name="lab", host="127.0.0.1", port=ssh.port, username="tester", auth="password"))
            from unittest.mock import patch
            from dvsynq.transports import open_ssh_client, TransportError
            with patch.object(store, "resolve_credentials", return_value=dict(s, username="different")), \
                    patch("dvsynq.transports._ssh_client") as client:
                with pytest.raises(TransportError, match="enrolled SSH account"):
                    open_ssh_client(s, store, "secret")
                client.assert_not_called()
            t = await core.open_session(s["id"], password="secret")
            assert t.status == "connected", t.reason
            with pytest.raises(ValueError):
                core.tabs.write(t, "hostname\r")
            with pytest.raises(ValueError):
                await core.tabs.exec(t, "hostname")
            with pytest.raises(ValueError):
                core.scripts.start(code="pass")
            p = core.guard.prepare(dict(tabs=[t.id], connections={t.id:t.connection_id}, command="hostname"))
            r = await core.guard.step(dict(id=p["id"], index=0))
            assert r["done"] and r["results"][0]["exit_code"] == 0
            assert not hasattr(t.transport, "chan")
        finally:
            await core.shutdown()
    try:
        asyncio.run(scenario())
    finally:
        ssh.close()


def test_review_in_browser(tmp_path):
    import pytest
    pw = pytest.importorskip("playwright.async_api")
    from aiohttp.test_utils import TestServer
    from dvsynq.testing import HOST_KEY, TestSSHServer
    from dvsynq.config import Store
    from dvsynq.server import App, build_app
    ssh = TestSSHServer()

    async def scenario():
        policy(tmp_path, [entry(ssh.port, "127.0.0.1", fingerprint(HOST_KEY))])
        store = Store(tmp_path)
        core = App(store)
        async with TestServer(build_app(core)) as server, pw.async_playwright() as driver:
            b = await driver.chromium.launch()
            pg = await b.new_page(viewport={"width": 1440, "height": 900})
            errors = []
            pg.on("pageerror", lambda e: errors.append(str(e)))
            await pg.goto(str(server.make_url("/?t=" + core.token)))
            await pg.wait_for_function("typeof ws !== 'undefined' && ws?.readyState === 1")
            s = store.upsert_session(dict(name="lab", host="127.0.0.1", port=ssh.port, username="tester", auth="password"))
            t = await core.open_session(s["id"], password="secret")
            assert t.status == "connected", t.reason
            await pg.wait_for_function("document.querySelector('#site-label').textContent.includes('Verified SSH')")
            assert "PROD" in await pg.inner_text("#site-label")
            await pg.click("#site-command")
            await pg.fill("#cmd-input", "hostname")
            await pg.press("#cmd-input", "Enter")
            await pg.wait_for_selector(".site-review")
            assert "ALPHA" in await pg.inner_text(".site-review")
            await pg.click(".site-review .mf .primary")
            await pg.wait_for_function("document.querySelector('[data-outcome]')?.textContent === 'Passed'")
            await pg.click(".site-review .mf .danger")
            await pg.fill("#cmd-input", "systemctl restart demo.service")
            await pg.press("#cmd-input", "Enter")
            await pg.fill("[data-phrase]", "PROD BRAVO")
            await pg.click(".site-review .mf .primary")
            assert "does not match" in await pg.inner_text("[data-progress]")
            await pg.click(".site-review .mf .danger")
            assert not core.guard.plans and not errors, errors
            await b.close()
    try:
        asyncio.run(scenario())
    finally:
        ssh.close()
