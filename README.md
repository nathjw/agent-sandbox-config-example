# Agent Sandbox example configuration

A small, portable starting point for [Agent Sandbox](https://github.com/nathjw/agent-sandbox).
It includes Claude Code, Codex, OpenCode, DSH Web and headless, and an optional
[Orchestrator harness](harnesses/orchestrator) using public daemon releases.
The [settings and instruction files](agents/README.md) contain no account
credentials. Each instruction file is an empty placeholder.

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
| [agents/codex](agents/codex) | Codex with a persistent workspace home and ASB-managed update checks |
| [agents/opencode](agents/opencode) | OpenCode with isolated state, LSP, broad in-VM permissions and portable UI defaults |
| [agents/dsh](agents/dsh) | DSH headless tasks using the harness's shared persistent home |
| [harnesses/dsh](harnesses/dsh) | DSH Web service, SSH tunnel, trimmed coding preset and telemetry disabled |
| [harnesses/orchestrator](harnesses/orchestrator) | Persistent guest service with desktop pairing over SSH and guest-managed updates |

The [development allowlist](profiles/development/ports.json) covers the listed
model APIs, Claude sites and their subdomains, GitHub CLI and release transfers,
npm, PyPI, Node.js build headers and Ubuntu package archives. It has no direct
network exceptions or host services. It allows secure WebSocket upgrades on
port 443 only for the Codex Responses paths under
`chatgpt.com/backend-api/codex/responses` (ChatGPT sign-in) and
`api.openai.com/v1/responses` (API key). Additional providers,
container registries or project dependencies may need extra entries.
The main [agent guide](https://github.com/nathjw/agent-sandbox/blob/main/docs/agents.md)
explains authentication and transport choices for the optional agents.

## Harness defaults

Only use `asb run` with workspaces you trust. Agents can run project code
and write files as the guest user without asking. The ASB hypervisor and
gateway provide isolation and enforce the network policy.

- **Claude Code** trusts the current workspace on launch, enables artifacts
  without auto-opening them and compacts idle sessions. Ordinary coding
  runs in `bypassPermissions` mode. The tool denylist
  limits auxiliary tools and agent types. Connectors, bundled skills, remote
  control, workflows, notifications, voice and suggestions are disabled.
- **Codex** trusts the current workspace for the invocation, runs with full
  access and no approval prompts, and leaves CLI update checks to ASB.
- **OpenCode** allows all tools, enables LSP and retains the portable CLI theme.
  Choose your own provider and model.
- **DSH** disables telemetry, built-in web tools and plugin-management tools.
  Web and headless default to `danger-full-access` inside the VM. Web uses the
  trimmed standard coding preset with planning and compaction. ACP retains
  its own launch policy.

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

The host prompts for the token and the gateway injects it. If you registered a
GitHub token before ASB added release uploads, re-add it in its original scope
to include `uploads.github.com`. See [GitHub authentication](https://github.com/nathjw/agent-sandbox/blob/main/docs/authentication.md#github-credentials-per-owner)
for per-owner tokens.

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
