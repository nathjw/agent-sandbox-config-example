# DSH Web and headless

This harness installs the public `@deepseek-ai/dsh` package and runs its Web
profile. ASB exposes it over an SSH tunnel; the browser service is inside the
sandbox. The development profile links the DSH CLI home to the same persistent
home, so provider settings and sessions are shared with the headless agent.

The portable settings retain the trimmed standard Web coding preset, planning
and compaction defaults, Web UI preferences and telemetry opt-outs. Built-in
web tools and plugin-management tools are disabled, including inside the
isolated standard Web preset. There is no private MCP replacement, provider
route, model catalogue, `.env` or credential.

The Web service and ASB headless agent default to
`DSH_PERMISSION_MODE=danger-full-access` inside the VM. The ASB network policy
and VM isolation still apply. ACP retains its own launch policy. All three
share the telemetry, web-tool and plugin-tool restrictions.

## Start it

After creating a sandbox named `sandbox-demo`, on the host:

```sh
asb secret add sandbox-demo deepseek --host api.deepseek.com --port 443 --header Authorization --scheme bearer
asb harness dsh sandbox-demo
```

Enter your real DeepSeek API key only at the host secret prompt. Open the local
URL printed by ASB. In DSH's **Settings → Models**, select DeepSeek, enter
`sk-asb-placeholder` as the key, and select a model. The gateway replaces the
placeholder Authorization header with your stored key for `api.deepseek.com`.
DSH creates its starter workspace at `/data/deepseek-harness/default-workspace`
on the persistent disk. To work on your ASB project, add
`/data/workspace/default` as a workspace and start a conversation there.

This requires your own DeepSeek API account/credit. For other providers, add
their API destinations to the network allowlist and configure corresponding
credentials. Entering a real key directly into DSH stores it in the sandbox.

Ctrl-C closes the SSH tunnel while leaving the service running. The printed
URL contains an access token; do not publish it. Run `asb harness dsh sandbox-demo`
again to reconnect with a fresh URL. Use `asb stop sandbox-demo` to stop the VMs.

## Headless use

After configuring the provider in Web:

```sh
asb run sandbox-demo --agent dsh -- "Inspect the project and run its tests"
```

The headless runner completes one task and exits. `agents/dsh/agent.json`
references this harness with `globalConfigHarness: dsh`; it has no duplicate
config seed. `profiles/development/profile.json` supplies `globalAgents.dsh`.

The home `/data/.config/harness/dsh` survives VM recreation while its workspace
disk is retained. Keep runtime credentials, sessions and generated profiles
there, not in this repository. Shared portable settings go in `config/cordis.patch.yml`; Web-specific
settings and the trimmed preset go in `config/profiles/web/cordis.patch.yml`.

See [ASB harness help](https://github.com/nathjw/agent-sandbox/blob/main/docs/harnesses.md)
and the [DSH user guide](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/guide/index.md).
