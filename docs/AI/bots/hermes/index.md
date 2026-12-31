---
title: "Hermes Agent by Nous Research"
description: "A persistent, self-improving AI agent with memory, reusable skills, scheduled automation, subagents and multiple execution environments."
tags:
  - hermes-agent
  - nous-research
  - ai-agents
  - persistent-memory
  - agent-skills
  - automation
  - subagents
---

# Hermes Agent by Nous Research

**Project:** [NousResearch/hermes-agent on GitHub](https://github.com/NousResearch/hermes-agent)
**Website and documentation:** [hermesagent.com](https://hermesagent.com/)
**Licence:** MIT

Hermes Agent is a general-purpose assistant designed to retain useful context between sessions and improve its ability to perform recurring tasks. It can remember user preferences, search conversation history and turn successful multi-step work into reusable skills. It can run on a laptop or server and be accessed through a terminal or supported messaging platforms.

![Hermes Agent concept: conversations and task outcomes feed persistent memory and reusable skills, which help future tasks.](images/hermes-memory-skills-loop.svg)

## What it does

- **Persistent memory:** stores useful preferences and context so the user does not need to repeat them in every conversation.
- **Session search:** searches previous conversations, including full-text search and language-model summarisation for cross-session recall.
- **Reusable skills:** can create skills after complex tasks and refine them through later use. The project states compatibility with the Agent Skills open standard.
- **Multi-channel access:** provides a command-line interface and gateway integrations for platforms including Telegram, Discord, Slack, WhatsApp and Signal.
- **Scheduled automation:** includes a cron scheduler for recurring tasks such as reports, backups and audits, with delivery to a configured platform.
- **Subagents:** can spawn isolated agents for parallel workstreams, with configurable providers, models and limits.
- **Flexible execution:** supports several terminal backends, including local execution, Docker, SSH, Modal, Daytona and Vercel Sandbox, with additional plugin backends.
- **Model choice:** supports Nous Portal, OpenRouter, OpenAI and custom or other compatible endpoints. The model can be changed without rewriting the agent's workflow.

## How the learning loop works

Hermes is not a model that retrains its neural-network weights every time it is used. Its “self-improving” description refers mainly to a software-level learning loop:

1. The agent receives a task and uses its available tools.
2. Useful outcomes, preferences or task procedures can be captured in memory or a skill.
3. Later sessions can retrieve that context or invoke the skill.
4. The user can correct, refine or remove stored material as needed.

This can make repeated workflows more efficient, but a stored skill is still an instruction or procedure. It should be reviewed like code, especially when it can invoke tools, access files or run commands.

## Deployment options

Hermes offers a CLI and desktop/mobile experiences. The repository currently documents installers for Linux, macOS and Windows, including native Windows installation as well as WSL2. Its terminal backends allow the agent to execute in a local environment or in isolated/remote environments such as Docker, SSH or supported sandbox services.

The actual isolation level depends on the selected backend and configuration. Running an agent locally is not the same as running it in a sandbox.

## Security and privacy considerations

- A memory system may retain sensitive preferences, project details or conversation context. Understand where the memory store lives and who can access it.
- The configured model provider receives the prompts and context sent to it. Choosing a local endpoint may reduce third-party exposure, but messaging channels and other integrations still have independent data flows.
- Treat generated skills as executable operational instructions: inspect them, limit tool permissions and keep secrets out of untrusted context.
- Scheduled jobs and subagents can continue work without an active conversation. Use explicit scope, resource limits and review points.
- Choose execution backends with clear isolation boundaries before granting access to private files, credentials or production systems.

## When it may be useful

Hermes is especially interesting when you want an assistant that accumulates reusable procedures, remembers context across sessions, runs scheduled tasks and delegates larger jobs to subagents. It is a different emphasis from a desktop-computer-use product: its distinctive value is the persistent memory-and-skill loop combined with flexible execution backends and messaging access.

## Sources and further reading

- [Hermes Agent repository and README](https://github.com/NousResearch/hermes-agent)
- [Hermes Agent documentation](https://hermesagent.com/)
- [Agent Skills open standard](https://agentskills.io/)
