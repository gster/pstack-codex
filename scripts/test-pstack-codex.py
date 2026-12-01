"""Install the local checkout (or a Git marketplace) and probe a fresh Codex runtime."""
import argparse
import asyncio
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = "pstack@pstack-codex"


async def catalog(project, env):
    server = await asyncio.create_subprocess_exec(
        "codex", "app-server", "--stdio", cwd=project, env=env,
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.DEVNULL, limit=8 * 1024 * 1024,
    )

    async def send(message):
        server.stdin.write(json.dumps(message).encode() + b"\n")
        await server.stdin.drain()

    async def call(request_id, method, params):
        await send({"id": request_id, "method": method, "params": params})
        while True:
            line = await server.stdout.readline()
            if not line:
                raise RuntimeError(f"app-server exited during {method}")
            result = json.loads(line)
            if result.get("id") == request_id:
                if "error" in result:
                    raise RuntimeError(result["error"])
                return result["result"]

    try:
        await call(1, "initialize", {"clientInfo": {"name": "pstack-smoke", "version": "1"}})
        await send({"method": "initialized"})
        result = await call(2, "skills/list", {"cwds": [str(project)], "forceReload": True})
        return result["data"][0]
    finally:
        if server.returncode is None:
            server.terminate()
        await server.wait()


def smoke(source, ref):
    with tempfile.TemporaryDirectory(prefix="pstack-codex-") as tmp:
        temp = Path(tmp).resolve()
        project = temp / "project"
        project.mkdir()
        profile = temp / "profile"
        profile.mkdir()
        env = dict(os.environ, CODEX_HOME=str(profile))

        def run(*args, code=0):
            result = subprocess.run(args, cwd=project, env=env, capture_output=True,
                                    text=True, timeout=180)
            if result.returncode != code:
                raise RuntimeError(f"{args[0]} returned {result.returncode}: {result.stderr[-1500:]}")
            return result.stdout

        def cli(*args):
            return json.loads(run("codex", "plugin", *args, "--json"))

        cli("marketplace", "add", source, *(["--ref", ref] if ref else []))
        available = cli("list", "--available")["available"]
        assert [entry["pluginId"] for entry in available if entry["pluginId"] == PLUGIN] == [PLUGIN]
        installed = Path(cli("add", PLUGIN)["installedPath"])
        entry = asyncio.run(asyncio.wait_for(catalog(project, env), timeout=45))
        expected = {f"pstack:{f.parent.name}" for f in (ROOT / "pstack/skills").glob("*/SKILL.md")}
        rows = [s for s in entry["skills"] if s.get("pluginId") == PLUGIN]
        assert {s["name"] for s in rows if s["enabled"]} == expected, [s["name"] for s in rows]
        assert len(rows) == len(expected)
        assert not [e for e in entry["errors"] if str(installed) in str(e)]
        explicit = set()
        for row in rows:
            skill = Path(row["path"]).resolve()
            assert installed.resolve() in skill.parents and skill.is_file()
            policy = (skill.parent / "agents/openai.yaml").read_text()
            if "allow_implicit_invocation: false" in policy:
                explicit.add(row["name"])
        assert expected - explicit == {"pstack:setup-pstack"}
        playbooks = list((installed / "skills/poteto-mode/playbooks").glob("*.md"))
        assert {p.name for p in playbooks} == {p.name for p in (ROOT / "pstack/skills/poteto-mode/playbooks").glob("*.md")}
        print(f"{len(rows)} enabled skills; {len(explicit)} explicit; {len(playbooks)} playbooks")

        models = installed / "skills/setup-pstack/scripts/models.mjs"
        role = "interrogate-reviewers"
        assert json.loads(run("node", models, "get", role))["seats"] == ["inherit", "inherit"]
        seats = [{"model": "test-fixture", "effort": "high"}, "inherit"]
        run("node", models, "set", role, json.dumps(seats))
        run("node", models, "set", role, "[]", code=1)
        assert json.loads(run("node", models, "get", role))["seats"] == seats
        assert json.loads(run("node", models, "get", "arena-runners"))["source"] == "default"
        engine = installed / "skills/statechart/scripts"
        assert (engine / "lean").is_dir()
        if env.get("TLA2TOOLS"):
            case = engine / "test/corpus/FirstRule"
            out = temp / "chart"
            run("node", engine / "statechart.ts", case / "FirstRule.tla", "--out", out, code=1)
            assert "NotOne breaks" in (out / "report.md").read_text()
            assert (out / "chart.mmd").stat().st_size > 0
            print("installed TLA+ engine reported the expected broken invariant")
        cli("remove", PLUGIN)
        cli("marketplace", "remove", "pstack-codex")
        assert not installed.exists()
        print("panel preferences round-tripped; plugin and marketplace removed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default=str(ROOT))
    parser.add_argument("--ref")
    args = parser.parse_args()
    smoke(args.source, args.ref)
