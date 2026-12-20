"""CI-only guard exercise against the disposable loopback OpenSSH and kind fixtures."""
import asyncio
import json
import os
import subprocess
import tempfile
from pathlib import Path

from dvsynq.config import Store
from dvsynq.server import App


def kubectl(*args):
    return subprocess.check_output(["sudo", "-H", "-u", "opsuser", "kubectl", "--context", "kind-dvsynq", *args],
                                   text=True).strip()


def replicas():
    return kubectl("-n", "prod-demo", "get", "deployment", "web", "-o", "jsonpath={.spec.replicas}")


async def exercise(root, row, expect_success):
    (root / "site-policy.json").write_text(json.dumps(dict(version=1, targets=[row])))
    store = Store(root)
    core = App(store, cli=True)
    await core.startup()
    try:
        s = store.upsert_session(dict(name="managed", host="127.0.0.1", port=2222, username="opsuser", auth="password"))
        t = await core.open_session(s["id"], password="E2e-Passw0rd!")
        assert t.status == "connected", t.reason
        body = dict(tabs=[t.id], connections={t.id:t.connection_id}, kube=dict(
            context="kind-dvsynq", namespace="prod-demo", action="scale", deploy="web", replicas=1))
        p = core.guard.prepare(body)
        try:
            result = await core.guard.step(dict(id=p["id"], index=0, phrase="LAB ALPHA"))
        except ValueError as exc:
            if expect_success or "Cluster identity" not in str(exc):
                raise
            assert replicas() == "2"
            print("Rejected mismatched cluster UID. Deployment unchanged.")
        else:
            assert expect_success and result["done"] and not result["results"][0]["error"], result
            assert replicas() == "1"
            print("Verified SSH host, API endpoint, cluster UID, RBAC, deployment, dry-run and scale.")
    finally:
        await core.shutdown()


async def main():
    assert os.environ.get("GITHUB_ACTIONS") == "true" and os.environ.get("DVSYNQ_KIND_FIXTURE") == "1"
    assert "dvsynq" in subprocess.check_output(["sudo", "kind", "get", "clusters"], text=True).splitlines()
    server = kubectl("config", "view", "--minify", "-o", "jsonpath={.clusters[0].cluster.server}")
    assert server.startswith("https://127.0.0.1:") and replicas() == "2"
    uid = kubectl("get", "namespace", "kube-system", "-o", "jsonpath={.metadata.uid}")
    pins = [subprocess.check_output(["ssh-keygen", "-lf", f"/etc/ssh/ssh_host_{alg}_key.pub"], text=True).split()[1]
            for alg in ("ed25519", "ecdsa")]
    row = dict(site="ALPHA", environment="LAB", host="127.0.0.1", port=2222, user="opsuser", pins=pins,
               cluster=dict(context="kind-dvsynq", server=server, uid="wrong", namespaces=["prod-demo"]))
    with tempfile.TemporaryDirectory() as tmp:
        await exercise(Path(tmp), row, False)
        row["cluster"]["uid"] = uid
        await exercise(Path(tmp), row, True)


if __name__ == "__main__":
    asyncio.run(main())
