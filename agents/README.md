# Portable agent defaults

These settings are intended for agents running inside ASB's VM boundary.
They keep normal coding operations available while trimming optional tools,
remote features and background traffic.

| Agent | Retained defaults |
|---|---|
| Claude | `bypassPermissions` for ordinary coding, the auxiliary-tool denylist, disabled automatic mode, feature switches, nonessential-traffic opt-out, high effort, memory and session-retention settings |
| Codex | Persistent workspace home and generic guidance to use small experiments and targeted checks |
| OpenCode | Isolated workspace state, LSP, broad in-VM permissions and the portable CLI theme |
| DSH | Shared harness home, telemetry/web/plugin-tool restrictions and the trimmed Web preset; see [DSH setup](../harnesses/dsh) |

Claude's denylist removes notebook editing, worktree helpers, push notifications,
feedback/onboarding helpers, design/reporting/remote-trigger tools, and selected
auxiliary agent types. Its other switches disable bundled skills, Agent View,
remote control, workflows, artifacts, channels, voice and prompt suggestions.
Claude.ai connectors remain disabled, and no plugins or marketplaces are
automatically enabled. The complete settings are in
[settings.json](claude/config/settings.json).

The broad permission modes apply inside the VM. Tool and feature restrictions
do not prevent an agent with shell access from running equivalent commands;
ASB's host-enforced isolation and gateway policy remain the security boundary.
Configure token permissions and allowed destinations for the work you want
the agent to perform. The profile enables host-managed GitHub injection.

The example leaves model/provider selection to the agent setup. Private model
routes, MCP credentials, organization-specific connector/skill lists and
personal status-line scripts are omitted. Claude memory uses its normal agent
home rather than a forced shared memory directory.

Global mappings also apply these seeds to the CLI homes used by shell/service
launches. Workspace launches retain their own agent homes; DSH explicitly
shares its persistent harness home. After pulling changes, start a fresh agent
session to load them.
