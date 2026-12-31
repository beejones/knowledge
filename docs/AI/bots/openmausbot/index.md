---
title: "OpenMausBot: a team of AI bots with computer use"
description: "An open-source Grok Bot alternative that brings configurable agent engines, computer use, approvals and bot orchestration into a desktop workspace."
tags:
  - openmausbot
  - ai-agents
  - multi-agent-systems
  - computer-use
  - mcp
  - desktop-automation
  - open-source
---

# OpenMausBot: a team of AI bots with computer use

**Project:** [milind-soni/OpenMausBot on GitHub](https://github.com/milind-soni/OpenMausBot)
**Website:** [mausbot.com](https://www.mausbot.com/)
**Positioning:** an independent, open-source alternative inspired by Grok Bot. It is not affiliated with or endorsed by xAI.

OpenMausBot is a desktop chat workspace for creating and coordinating multiple AI bots. Rather than being tied to one model, it can connect to agent engines such as Claude and Codex through their local command-line interfaces, and to Grok Build through its SDK. It combines conversations, tasks, team coordination, tool use, approvals and computer-use capabilities in one application.

![OpenMausBot architecture: the desktop UI communicates with a harness that coordinates agent drivers, approvals, tools and computer environments.](images/openmausbot-architecture.svg)

## What it does

- **Multiple bots and teams:** create bots with their own instructions, skills, roles and conversations; organise them into channels and group workflows.
- **Bring your own agent engine:** connect supported local agent CLIs and other compatible engines rather than relying on one fixed model provider.
- **Computer use:** bots can work with a local computer through the CUA driver or use an isolated cloud computer through the Boat integration. Capabilities differ by operating system and session type.
- **Approvals:** the harness brokers permission requests so actions that need authorisation can be surfaced to the user.
- **MCP integration:** a stdio MCP server exposes a bounded control plane for inspecting and managing bots, channels and tasks from external clients such as Claude Desktop or Cursor.
- **Voice and connected apps:** optional integrations provide spoken replies, voice calls and connections to services such as Gmail, Slack and GitHub.
- **Automation:** a CLI can set up teams, run tasks and export results, which makes scripted and CI workflows possible.

## Architecture

The project separates the desktop interface from the agent runtime:

1. The **React/Electron application** presents chats, bot configuration, the model picker and computer controls.
2. The **harness server** owns agent processes, selects a driver, brokers approvals and exposes an HTTP API plus a server-sent-events (SSE) stream.
3. **Driver adapters** translate provider-specific protocols into a common event stream.
4. **Tools and computer environments** provide integrations, native computer use or a cloud computer, subject to configured permissions.

This separation is useful because the user interface does not have to implement a different transport for every model or agent. The harness normalises those providers behind a common runtime interface.

## Platforms and maturity

The upstream project lists released desktop builds for macOS and Windows, with Ubuntu 24.04 x64 still described as beta. Some capabilities are platform-specific: for example, local computer control on Linux is restricted, and Wayland is deliberately fail-closed in the documented configuration. Check the current platform capability table before choosing a deployment.

The project describes itself as early but functional. Expect fast development and check the release notes for changes in supported drivers, integrations and platform capabilities.

## Privacy, licensing and costs

- The project documents an **Off the grid** privacy setting. Its README says that when enabled, the application sends no usage information; other optional telemetry switches have their own defaults and behaviour. Review the current privacy documentation rather than assuming every integration is local.
- Model prompts are sent to whichever model provider you configure. Connected services, voice providers and cloud-computer integrations also have their own data flows and terms.
- The open-source portion is licensed under **Apache License 2.0**. The `enterprise/` directory is explicitly excluded and is source-available under a separate licence; do not assume the whole repository has one licence.
- Optional third-party services, including cloud computers and some voice or app integrations, may require separate accounts, API keys or payment.

## When it may be useful

OpenMausBot is worth evaluating if you want to coordinate several specialised agents through a visual desktop interface, allow them to work with applications, and keep an approval boundary between an agent's proposal and a consequential action. It is less suitable if you need a completely offline system without external models or third-party integrations.

## Sources and further reading

- [OpenMausBot repository and README](https://github.com/milind-soni/OpenMausBot)
- [OpenMausBot licensing notes](https://github.com/milind-soni/OpenMausBot/blob/main/LICENSING.md)
- [OpenMausBot privacy and self-hosting documentation](https://github.com/milind-soni/OpenMausBot/tree/main/docs)
