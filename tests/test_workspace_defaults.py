import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import tempfile
import tomllib
import unittest

AGENTS = Path(__file__).resolve().parents[1] / "agents"


class WorkspaceDefaultsTest(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.workspace = Path(root.name) / "my.project"
        self.workspace.mkdir()
        self.home = Path(root.name) / "agent home"

    def launch(self, agent, **env):
        source = AGENTS / agent
        if (source / "config").exists():
            shutil.copytree(source / "config", self.home, dirs_exist_ok=True)
        manifest = json.loads((source / "agent.json").read_text())
        # Exercise the actual ASB shell command with an offline CLI stand-in.
        command = manifest["run"].replace("{agentHome}", str(self.home))
        prompt = "don't expand $HOME"
        command = command.replace("{args}", shlex.quote(prompt))
        stub = manifest["name"] + '() { printf "%s\\n" "${DSH_PERMISSION_MODE-}" "$@"; }; '
        result = subprocess.run(
            ["bash", "-c", stub + command], cwd=self.workspace,
            env={"PATH": os.environ["PATH"], **env}, capture_output=True, text=True, check=True,
        )
        mode, *args, forwarded = result.stdout.splitlines()
        self.assertEqual(forwarded, prompt)
        return mode, args

    def test_claude_preserves_account_and_other_projects(self):
        for manifest in AGENTS.glob("*/agent.json"):
            if json.loads(manifest.read_text())["name"] != "claude":
                continue
            agent = manifest.parent.name
            with self.subTest(agent=agent):
                self.home = self.workspace.parent / agent
                self.home.mkdir()
                state = self.home / ".claude.json"
                current = {"disabledMcpServers": ["example"]}
                config = {"oauthAccount": {"id": "example"}, "projects": {
                    "/other": {"hasTrustDialogAccepted": False}, str(self.workspace): current,
                }}
                state.write_text(json.dumps(config))
                self.launch(agent)
                current["hasTrustDialogAccepted"] = True
                self.assertEqual(json.loads(state.read_text()), config)
                settings = json.loads((self.home / "settings.json").read_text())
                self.assertEqual(settings["permissions"]["defaultMode"], "bypassPermissions")
                self.assertTrue(settings["skipDangerousModePermissionPrompt"])

    def test_claude_fresh_home_and_invalid_state(self):
        self.launch("claude")
        state = self.home / ".claude.json"
        self.assertEqual(json.loads(state.read_text())["projects"], {
            str(self.workspace): {"hasTrustDialogAccepted": True},
        })
        state.write_text("{invalid")
        with self.assertRaises(subprocess.CalledProcessError):
            self.launch("claude")
        self.assertEqual(state.read_text(), "{invalid")

    def test_codex_trust_and_permissions(self):
        _, args = self.launch("codex")
        self.assertEqual(args[::2], ["-c"] * 3)
        options = tomllib.loads("\n".join(args[1::2]))
        self.assertEqual(options["projects"], {str(self.workspace): {"trust_level": "trusted"}})
        self.assertEqual(options["approval_policy"], "never")
        self.assertEqual(options["sandbox_mode"], "danger-full-access")

    def test_headless_default_and_override(self):
        self.assertEqual(self.launch("dsh"), ("danger-full-access", ["--profile", "headless"]))
        self.assertEqual(self.launch("dsh", DSH_PERMISSION_MODE="workspace-write")[0], "workspace-write")

    @unittest.skipUnless(shutil.which("dsh"), "requires DSH to compose the Web profile")
    def test_dsh_web_workspace_without_desktop_documents(self):
        shutil.copytree(AGENTS.parent / "harnesses/dsh/config", self.home)
        profile = subprocess.run(
            ["dsh", "--profile", "web", "--dump-config"], cwd=self.workspace,
            env={"PATH": os.environ["PATH"], "HOME": str(self.workspace.parent),
                 "DSH_HOME": str(self.home), "DSH_TELEMETRY_DISABLED": "1"},
            capture_output=True, text=True, check=True,
        )
        self.assertRegex(profile.stdout, r"(?m)^- id: workspace-controller\n(?:  .*\n)*    documentsDirectory: /data$")

    def test_opencode_allows_tools(self):
        for manifest in AGENTS.glob("*/agent.json"):
            if json.loads(manifest.read_text())["name"] != "opencode":
                continue
            path = manifest.parent / "config/opencode.json"
            permissions = json.loads(path.read_text())["permissions"]
            self.assertEqual(permissions[-1], {"action": "*", "resource": "*", "effect": "allow"})
