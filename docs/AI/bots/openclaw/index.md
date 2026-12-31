---
title: "OpenClaw: a personal AI assistant across your devices"
description: "An open-source personal assistant built around a Gateway that connects model providers, messaging channels, tools, skills and companion devices."
tags:
  - openclaw
  - ai-agents
  - personal-assistant
  - messaging-integration
  - ai-gateway
  - local-first
  - automation
---

# OpenClaw: a personal AI assistant across your devices

**Project:** [openclaw/openclaw on GitHub](https://github.com/openclaw/openclaw)
**Website:** [openclaw.ai](https://openclaw.ai/)
**Documentation:** [docs.openclaw.ai](https://docs.openclaw.ai/)
**Licence:** MIT

OpenClaw is an open-source personal AI assistant designed to meet users in messaging applications and on their own devices. Instead of building a separate assistant for every channel, it uses one central **Gateway** to manage sessions, tools, events and channel connections. The model provider and additional capabilities can be changed through configuration, tools, skills and plugins.

![OpenClaw architecture: messaging channels and companion devices connect through a Gateway to a model provider and controlled tools.](images/openclaw-gateway-architecture.svg)

## What it does

- **Messaging channels:** connects an assistant to services including WhatsApp, Telegram, Slack, Discord, Google Chat, Signal, iMessage and other supported channels.
- **Central Gateway:** acts as the local control plane for sessions, tool execution, events and channel connections.
- **Flexible model providers:** works with hosted and local model providers; model integrations and agent harnesses can be changed without replacing the Gateway concept.
- **Tools, skills and plugins:** extend the assistant with additional capabilities and reusable workflows.
- **Companion apps and nodes:** supported devices can add voice, camera, screen, Canvas and device-local actions.
- **Multiple interfaces:** the Control UI, command-line interface and terminal UI connect to the Gateway.
- **Personal or shared use:** the same Gateway architecture can be configured for one user or for a shared assistant, but access control and deployment configuration then become especially important.

## Architecture

1. **Channels** receive messages from the services where the user communicates.
2. The **Gateway** manages sessions, routes events and connects the assistant to tools and model providers.
3. The **model** interprets the task and decides what response or tool call to propose.
4. **Tools, skills and plugins** provide actions or external capabilities, subject to the configured policy and execution environment.
5. The assistant returns results through the originating channel or a configured device interface.

The project describes its design principle as a trusted Gateway combined with untrusted execution and policy enforced by code. This is a useful security boundary, but it does not mean every tool action is automatically sandboxed.

## Security: important before exposing it remotely

OpenClaw's own README warns that incoming messages must be treated as untrusted input. Unknown direct-message senders are paired by default on supported channels. It also notes that tools in the main session run on the host unless sandboxing is configured.

Before connecting multiple users or exposing a Gateway beyond your machine:

- read the official security, exposure and sandboxing guides;
- keep the Gateway behind appropriate authentication and network controls;
- pair only trusted senders and restrict who can invoke tools;
- configure sandboxing for untrusted or higher-risk sessions;
- apply least privilege to file, shell, browser and device permissions;
- review update and telemetry settings. The README says the daily update check is enabled by default and records version/platform details; anonymous feature statistics are opt-in.

The project states that state, memory and credentials are stored on the user's hardware, but prompts are sent to the configured model provider and messages traverse the selected chat platforms. “Local-first” therefore does not mean that every part of every conversation stays on the device.

## When it may be useful

OpenClaw is a strong candidate when you want one assistant accessible from the messaging applications you already use, with a Gateway coordinating sessions and a configurable set of model providers and tools. It is particularly flexible, but the breadth of its integrations makes careful configuration and ongoing security maintenance important.

## Sources and further reading

- [OpenClaw repository and README](https://github.com/openclaw/openclaw)
- [OpenClaw documentation](https://docs.openclaw.ai/)
- [Security guide](https://docs.openclaw.ai/security)
- [Sandboxing guide](https://docs.openclaw.ai/sandboxing)
- [OpenClaw Foundation](https://openclaw.org/)
