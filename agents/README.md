# Portable agent defaults

Each CLI has example settings and an instruction file containing only a
placeholder. Edit the files in your fork to supply your own defaults.

| Harness | Settings | Instructions |
|---|---|---|
| Claude Code | [settings.json](claude/config/settings.json) | [CLAUDE.md](claude/config/CLAUDE.md) |
| Codex | [config.toml](codex/config/config.toml) | [AGENTS.md](codex/config/AGENTS.md) |
| OpenCode | [opencode.json](opencode/config/opencode.json) and [cli.json](opencode/config/cli.json) | [AGENTS.md](opencode/config/AGENTS.md) |
| DSH Web and headless | [cordis.patch.yml](../harnesses/dsh/config/cordis.patch.yml) and [Web overrides](../harnesses/dsh/config/profiles/web/cordis.patch.yml) | [AGENTS.md](../harnesses/dsh/config/AGENTS.md) |
| Orchestrator service | [harness.json](../harnesses/orchestrator/harness.json) | [Project template](../harnesses/orchestrator/config/AGENTS.md) |

The development profile's `globalAgents` mappings seed the CLI homes used by
shells and [Orchestrator](../harnesses/orchestrator). Workspace launches use
separate homes except for [DSH](../harnesses/dsh), which shares one persistent
home across Web, headless and ACP. Keep DSH settings under `harnesses/dsh/config/`.
ASB rejects a second seed under `agents/dsh/config/`.

Claude Code enables artifacts without automatically opening them and uses
idle compaction. Its tool denylist covers auxiliary agent types, worktree
helpers, notebook editing, notifications and feedback tools. Claude.ai
connectors are disabled. Model selection and the compaction window follow
the chosen model's defaults.

Codex leaves update checks to ASB. OpenCode keeps its isolated workspace state,
LSP and CLI theme. Configure your own provider and authentication. Keep private
model routes, credentials and personal settings out of the public example.

## Software updates

The four CLI manifests declare npm update policies. DSH Web and headless
share one executable and policy. To check versions in a running sandbox and
update a selected tool, replace `sandbox-demo` with your sandbox name.

```sh
asb update sandbox-demo --check
asb update sandbox-demo --agent codex
asb update sandbox-demo --harness dsh
```

ASB stages updates for managed npm installations. The native Claude installer
has its own update path. See [ASB software updates](https://github.com/nathjw/agent-sandbox/blob/main/docs/agents.md#software-updates)
for adoption and version pinning. Use `asb config pull` to refresh the settings
files and start a fresh agent session to load them.
