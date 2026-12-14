# Agent Sandbox example configuration

A small, portable starting point for [Agent Sandbox](https://github.com/nathjw/agent-sandbox).
It includes Claude Code, Codex, OpenCode, DSH Web and headless, and an optional
[Orchestrator harness](harnesses/orchestrator). Orchestrator requires access to
private releases or a local daemon bundle. The example contains no account
credentials or personal agent instructions.

## Use it

Install `asb` using the [main walkthrough](https://github.com/nathjw/agent-sandbox#1-install),
then run these commands on your host:

```sh
asb config set nathjw/agent-sandbox-config-example
asb auth login claude
asb auth status
```

From a Git project with an initial commit and a configured Git identity:

```sh
asb new --profile development --agent claude --cpus 2 --memory 4G
asb run
```

The first creation builds the VM templates and copies your project into the
sandbox. On later visits, run `asb run` from the same project repository.
Follow the [authenticated-agent walkthrough](https://github.com/nathjw/agent-sandbox#3-start-claude-in-your-project)
for the full setup, checking the connection, syncing changes and cleanup.

## What is included

| Location | Purpose |
|---|---|
| [profiles/development](profiles/development) | Ubuntu guest, explicit public-service allowlist, GitHub credential injection enabled |
| [agents/claude](agents/claude) | Claude Code with host-managed authentication, trimmed features and tool deny rules |
| [agents/codex](agents/codex) | Codex with a persistent workspace home and brief generic project guidance |
| [agents/opencode](agents/opencode) | OpenCode with isolated state, LSP, broad in-VM permissions and portable UI defaults |
| [agents/dsh](agents/dsh) | DSH headless tasks using the harness's shared persistent home |
| [harnesses/dsh](harnesses/dsh) | DSH Web service, SSH tunnel, trimmed coding preset and telemetry disabled |
| [harnesses/orchestrator](harnesses/orchestrator) | Orchestrator daemon with desktop pairing over SSH and host-managed updates |

The profile allows the listed public model APIs, GitHub downloads, npm, PyPI,
Node.js build headers, and Ubuntu package archives. It has no direct-network exceptions, host
services or WebSocket grants. It is not a universal allowlist: another model
provider, container registry or project dependency may need extra entries.
The main [agent guide](https://github.com/nathjw/agent-sandbox/blob/main/docs/agents.md)
explains authentication and transport choices for the optional agents.

## Harness defaults

These defaults trim optional harness features while keeping coding operations
usable inside the VM. The ASB hypervisor and gateway provide the isolation
and network boundary; the guest agents have broad access within that boundary.

- **Claude:** nonessential traffic, bundled skills, remote control, workflows,
  artifacts, notifications, voice and suggestion features are disabled. A tool
  denylist removes selected auxiliary tools and agent types. Ordinary coding
  runs in `bypassPermissions` mode, with the same high-effort and session
  defaults as the source configuration. Connectors are disabled and no plugins
  or private marketplaces are automatically enabled.
- **OpenCode:** LSP is enabled, permissions allow normal in-VM operations, and
  the portable CLI theme is retained. Choose your own provider/model; the
  private model gateway and MCP connection are not included.
- **DSH:** telemetry, built-in web tools and plugin-management tools are
  disabled. Its Web profile uses the trimmed standard coding preset, including
  planning and compaction defaults, and `danger-full-access` inside the VM.
  No private MCP substitute is installed. Headless/ACP keep their own launch
  permission policy and receive the shared feature restrictions.

Global mappings for Claude, Codex, OpenCode and DSH seed the same portable
settings for direct CLI/service launches. DSH Web and headless sessions share
`/data/.config/harness/dsh`; workspace launches of the other agents retain
separate homes. See [agent defaults](agents/README.md) and [DSH](harnesses/dsh).

GitHub credential injection is enabled. Supply your own host-stored token to
let the agent use authenticated GitHub operations. From your project's host
checkout, after `asb new`:

```sh
asb secret add gh
asb run
```

The key is prompted on the host and injected by the gateway. No GitHub token
is bundled with this repository. Use a token with the permissions required
for your repositories; see [authentication](https://github.com/nathjw/agent-sandbox/blob/main/docs/authentication.md).

## Make it yours

Fork this repository, keep a `main` branch, then point `asb` at your fork:

```sh
asb config set YOUR-ACCOUNT/YOUR-CONFIG-REPO
```

Replace that placeholder with the actual repository. Commit and push edits
to `main`, then run `asb config pull`. Every normal command also checks for
updates. The next agent/harness launch refreshes the settings it manages;
restart existing sessions to load them.

All three directories (`agents/`, `profiles/`, `harnesses/`) must exist in the
committed tree. Manifests contain executable commands, so only use a config
repository you trust. See the main [configuration guide](https://github.com/nathjw/agent-sandbox/blob/main/docs/configuration.md)
for sync, caching and seed behaviour.

Keep API keys, `.env` files, logins, sessions and account files out of Git.
Use `asb auth` or the host secret store for supported authentication; native
agent logins made inside the sandbox keep credentials there. The example's
`.gitignore` is a guard against common mistakes, not a secret scanner.

Licensed under [MIT](LICENSE).
