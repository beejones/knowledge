---
title: "AI Bots and Autonomous Agents"
description: "Open-source AI assistants and agent platforms that can use tools, remember context and carry out workflows."
tags:
  - ai-agents
  - ai-assistants
  - open-source
  - agent-orchestration
  - automation
---

# AI Bots and Autonomous Agents

This section collects open-source assistants and agent platforms that go beyond a single chat interface. They can connect to models, tools, messaging channels, desktop environments and persistent memory to help carry out multi-step tasks.

The three projects below take different approaches:

| Project | Main idea | Distinguishing features | Licence notes |
|---|---|---|---|
| [OpenMausBot](openmausbot/index.md) | A team of configurable bots in a desktop chat workspace | Multiple agent engines, computer use, approvals, MCP control plane and optional cloud computers | Apache-2.0 for the open-source edition; `enterprise/` has a separate source-available licence |
| [Hermes Agent](hermes/index.md) | A persistent assistant that builds reusable skills | Long-term memory, session search, scheduled tasks, subagents and multiple execution backends | MIT |
| [OpenClaw](openclaw/index.md) | A personal assistant connected to the messaging apps and devices you already use | A central Gateway, broad channel support, pluggable model providers, tools and skills | MIT |

## How to choose

- Choose **OpenMausBot** when you want a visual desktop workspace for a team of agents, with a central harness, approval flow and computer-use capabilities.
- Explore **Hermes Agent** when persistent memory, reusable skills, scheduled automations and delegating work to subagents are central to your workflow.
- Explore **OpenClaw** when you want one assistant reachable through several messaging platforms and devices, managed by a central Gateway.

These are active projects, so supported operating systems, model providers, integrations and security defaults can change. Check each project's documentation and release notes before installing it.

## Important security principle

An agent is only as safe as the tools and permissions it can use. Treat messages, documents and web pages as untrusted input; give agents the least privilege needed; isolate shell and browser execution where possible; protect API keys; and require approval for consequential actions. A local or open-source agent can still send prompts to external model providers or messaging services when configured to do so.

## Topics

<div class="grid cards" markdown>

-   [**Hermes Agent by Nous Research**](hermes/index.md)

    Hermes Agent is a general-purpose assistant designed to retain useful context between sessions and improve its ability to perform recurring tasks. It can remember user preferences, search conversation history and turn…

-   [**OpenClaw: a personal AI assistant across your devices**](openclaw/index.md)

    OpenClaw: a personal AI assistant across your

-   [**OpenMausBot: a team of AI bots with computer use**](openmausbot/index.md)

    OpenMausBot: a team of AI bots with computer

</div>
