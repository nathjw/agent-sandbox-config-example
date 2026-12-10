# Agent Sandbox example configuration

A small, portable starting point for [Agent Sandbox](https://github.com/nathjw/agent-sandbox).
It includes Claude Code, Codex, OpenCode, and a clean DSH browser/headless setup.
It contains no account credentials, private services or personal agent instructions.

## Use it

Install `asb` using the [main walkthrough](https://github.com/nathjw/agent-sandbox#1-install),
then run these commands on your host:

```sh
asb config set nathjw/agent-sandbox-config-example
asb auth login claude
```

From a Git project with an initial commit and a configured Git identity:

```sh
asb new --profile development --agent claude --cpus 2 --memory 4G
asb run
```

The first creation builds the VM templates and copies your project into the
sandbox. Follow the [expense-report walkthrough](https://github.com/nathjw/agent-sandbox#3-give-an-agent-a-real-task)
for a complete task, tests, sync back and cleanup.

## What is included

| Location | Purpose |
|---|---|
| [profiles/development](profiles/development) | Ubuntu guest, explicit public-service allowlist, no injected GitHub credentials |
| [agents/claude](agents/claude) | Claude Code with host-managed authentication; Claude.ai connectors disabled |
| [agents/codex](agents/codex) | Codex with a persistent workspace home and brief generic project guidance |
| [agents/opencode](agents/opencode) | OpenCode with isolated workspace state and empty provider/UI settings |
| [agents/dsh](agents/dsh) | DSH headless tasks using the harness's shared persistent home |
| [harnesses/dsh](harnesses/dsh) | DSH Web service, SSH tunnel, default permissions, telemetry disabled |

The profile allows the listed public model APIs, GitHub downloads, npm, PyPI,
Node.js build headers, and Ubuntu package archives. It has no direct-network exceptions, host
services or WebSocket grants. It is not a universal allowlist: another model
provider, container registry or project dependency may need extra entries.
The main [agent guide](https://github.com/nathjw/agent-sandbox/blob/main/docs/agents.md)
explains authentication and transport choices for the optional agents.

The only `globalAgents` mapping is DSH. Its browser and headless sessions share
`/data/.config/harness/dsh`; the other agents keep per-workspace homes.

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
