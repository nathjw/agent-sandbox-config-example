# Orchestrator

Run [Agent Orchestrator](https://github.com/nathjw/agent-orchestrator) inside
the sandbox and connect the desktop app through ASB's SSH tunnel. Use an ASB
version that supports `guestService`. Both Windows Hyper-V and Linux KVM use
the Linux x64 daemon in the guest.

## Start and pair

After [creating a sandbox](../../README.md#use-it), replace `sandbox-demo`
with its name and run this on the host.

```sh
asb harness orchestrator sandbox-demo
```

The guest downloads the public installer from GitHub and installs the latest
compatible stable release as the `ao-host.service` systemd user service.
No private repository access is required. The development profile allows the
installer, release API and asset downloads.

In the desktop app, open **Settings → Remote hosts**, add the **Address**
printed by ASB and enter the **Pairing code**. Keep the code private. Leave the
terminal open while connected. Ctrl-C closes the tunnel and leaves the daemon
running. Run the same command again for a fresh tunnel and code.

## Settings and persistence

[The harness settings](harness.json) define the installer, tunnel on guest
port 3011, pairing hook and local bundle options. The hook also tries to refresh
OpenCode's model catalog. The installation, data and pairings live under
`/data/.config/harness/orchestrator` and survive VM recreation when you retain
the workspace disk.

Orchestrator launches agents with the profile's [global agent settings](../../agents/README.md).
The [placeholder](config/AGENTS.md) is a template for a project. The guest
service does not load it as daemon-wide instructions.

## Updates and local bundles

Manage stable updates in **Settings → Remote hosts**. The daemon checks for
updates even when the desktop is closed. Automatic installation when idle is
off by default.

If migrating from host-managed updates, finish any outstanding deployment
with the previous ASB version first. Launch the new harness when idle. ASB
retires the old host schedule and switches to the persistent guest service.

To test a local Linux x64 daemon bundle, use a separate development sandbox.

```sh
asb harness orchestrator sandbox-demo --bundle /absolute/path/to/bundle.tar.gz
```

Local bundles stay pinned and use a separate system service. ASB prevents a
local bundle from replacing the guest-managed installation. See
[ASB harness bundles](https://github.com/nathjw/agent-sandbox/blob/main/docs/harness-bundles.md)
for recovery and rollback.
