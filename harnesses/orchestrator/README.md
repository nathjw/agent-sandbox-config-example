# Orchestrator

Run the Orchestrator daemon inside your sandbox and connect the desktop client
through ASB's SSH tunnel. Use an ASB build with managed harness releases and
host scheduling. Both Windows Hyper-V and Linux KVM use the Linux x64 bundle.

## Start and pair

The default release source is the private `nathanw-io/agent-orchestrator`
repository. Sign in to GitHub CLI on the **host** with read access to its
releases. ASB downloads and verifies the bundle on the host, then stages it
over SSH. The guest needs no release credentials or extra network rules.

After [creating a sandbox](../../README.md#use-it), replace `sandbox-demo`
with its name and run this on the host.

```sh
asb harness orchestrator sandbox-demo
```

In the desktop app, open **Remote hosts**, add the **Address** printed by ASB
and enter the **Pairing code**. Keep the code and daemon log private. Leave
the terminal open while connected. Ctrl-C closes the tunnel and leaves the
daemon running. Run the command again to reopen the tunnel and get a fresh code.

The tunnel forwards the authenticated endpoint on guest port 3011. The daemon
uses port 3001 internally. Startup also tries to refresh the OpenCode model
catalog. Service launches use the development profile's [global agent settings](../../agents/README.md).
Daemon data and pairings live under `/data/.config/harness/orchestrator/data`
and survive VM recreation when you retain the workspace disk.

## Updates and local bundles

The first launch selects the latest stable daemon release. Later launches reuse
the installed version. ASB registers a host task to check for releases every
six hours. **Auto-update when idle** is off by default. To inspect the task,
check for updates or apply one while idle, run the corresponding command.

```sh
asb update sandbox-demo --schedule status
asb update sandbox-demo --check
asb update sandbox-demo --harness orchestrator
```

If you already have a compatible Linux x64 daemon bundle, you can use it
without GitHub access, including on first launch.

```sh
asb harness orchestrator sandbox-demo --bundle /absolute/path/to/bundle.tar.gz
```

Local bundles stay pinned. To return to managed releases with host GitHub
access, run `asb update sandbox-demo --harness orchestrator --stable`.
See [ASB harness bundles](https://github.com/nathjw/agent-sandbox/blob/main/docs/harness-bundles.md)
for scheduling, rollback and recovery.
