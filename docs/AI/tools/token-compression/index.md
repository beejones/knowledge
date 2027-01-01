---
title: "Token compression with Caveman"
description: "How Caveman reduces coding-agent context, integrates with Codex and GitHub Copilot in VS Code, and connects to Caveman Cloud."
tags:
  - token-compression
  - context-engineering
  - ai-coding-agents
  - codex
  - github-copilot
  - caveman
---

# Token compression with Caveman

[Caveman](https://github.com/JuliusBrussee/caveman) is an open-source toolkit for making AI coding-agent sessions more token-efficient. Its original idea was simple: make an assistant express the same useful answer with fewer words. The project has grown beyond that response-style skill into a local compression engine, a proxy for coding agents, context-recovery tools and related utilities.

[Caveman Cloud](https://docs.caveman.so/cloud) is a separate hosted or customer-managed platform for building, deploying, observing and evaluating production AI agents. It complements the local tools, but it is not required to use local token compression.

> **Important distinction:** the Caveman response skill changes how the model writes. The local Engine/proxy changes selected input context before it reaches the model. Caveman Cloud provides hosted infrastructure, a model gateway, telemetry and evaluation. Installing one component does not mean the others are active.

## Why token compression matters

A coding agent repeatedly sends context to its model: instructions, conversation history, source files, diffs, terminal output, test logs, JSON responses and other tool results. In a long multi-step session, the same large output may be read again on many turns. The input and cache-read side can therefore cost more than the assistant's visible prose.

Caveman aims to reduce redundant or irrelevant context while retaining the details needed to complete the task. The benefit is largest in multi-turn, tool-heavy work with large logs, structured data, test output and code diffs. A short question with a short answer may have little to compress.

## The Caveman components

| Component | Purpose | Where it runs |
| --- | --- | --- |
| Response skill | Instructs the agent to answer more concisely while preserving code, commands, identifiers and important technical detail. | Inside the coding agent's skill or instruction system. |
| Local CLI and proxy | Starts a supported coding agent with its model traffic routed through a local Caveman endpoint. | On the developer's machine. |
| Engine | Detects eligible content such as logs, JSON, CSV, YAML, diffs and test output, then applies a matching transformation. | Locally, behind the proxy or through supported integrations. |
| Context recovery | Stores original bytes and gives the compressed representation a recovery reference, so the exact source can be retrieved when needed. | Locally by default. |
| Blocks and Browse | Reduce repeated command output and retrieve query-relevant browser content instead of dumping everything. | Local tools and supported agent integrations. |
| Caveman Cloud | Hosts agents and sandboxes, provides a multi-provider gateway, and records traces, costs and evaluation results. | Hosted service, customer VPC or on-premises deployment. |

The local Caveman repository is Apache-2.0 licensed. Check the current repository and individual package notices for the exact component and release you install.

## How local compression works

The local runtime sits between the coding agent and its model provider. A typical request follows this sequence:

1. **The agent builds a request.** It contains the current prompt plus the conversation and tool context the agent wants the model to see.
2. **The proxy receives the request.** The agent is configured or launched so supported model traffic is sent to a local Caveman endpoint.
3. **The Engine inspects eligible content.** It identifies payload shapes it knows how to handle, such as long logs, structured tables, JSON, YAML, diffs or test output. It does not blindly shorten every string.
4. **A content-aware transform is applied.** Query-aware trimming can retain lines relevant to the current question. Structured data can be represented more compactly, including with TOON where appropriate. Cache-safe folding is designed to reduce repeated context without needlessly invalidating prompt-cache prefixes.
5. **The original is retained for recovery.** Before a lossy transformation is sent onward, the Engine stores the exact original bytes in its local Context Recovery store and associates the compressed result with a recovery handle.
6. **The smaller request goes to the provider.** The model sees the compact representation. If the agent needs omitted detail, an integration with recovery tools can retrieve the original.

The safety rule is conservative: if content cannot be parsed, recovery cannot be stored, or the transformed result is not smaller, Caveman passes the original through instead of claiming a saving. Compression is not a guarantee that every request becomes smaller.

### Response compression is different

The response skill changes output style: it asks the model to avoid filler and use shorter phrasing. It does **not** compress the prompt, tool results, context files or model reasoning tokens. The skill itself also adds instruction text to the input. On a small task, its overhead can outweigh the shorter answer. Use provider-reported usage to measure the net effect.

## Integration with OpenAI Codex

Codex is a supported local CLI profile. Caveman's wrapper understands the OpenAI Responses protocol used by Codex and can launch Codex through the local proxy. The installer can also add a Codex session-start hook and skills so the response style is active automatically.

There are two distinct pieces:

- **Style integration:** the skill and session hook tell Codex to use Caveman's concise response style.
- **Input compression:** the `caveman codex` wrapper routes supported model traffic through the local Engine/proxy.

Install the Codex integration from a terminal:

```bash
npx -y github:JuliusBrussee/caveman -- --only codex
```

On npm 12 or newer, if npm reports `EALLOWGIT`, use the explicit opt-in:

```bash
npx --allow-git=root -y github:JuliusBrussee/caveman -- --only codex
```

The installer adds the skills and a small start-of-session hook. In Codex, run `/hooks` once and review/trust the Caveman hook. If Codex hooks are disabled, enable the `hooks` feature in `~/.codex/config.toml` as described in the current Caveman installation guide. To install only the skill without the hook, use:

```bash
npx skills add JuliusBrussee/caveman -a codex -g
```

Then invoke `$caveman` in Codex when you want the skill.

To use the **local compression proxy**, install the CLI runtime and launch Codex through it:

```bash
npm install -g @caveman-ai/cli
caveman setup --install
caveman codex
```

Pass normal Codex arguments after the command, for example `caveman codex --full-auto`. Check the installed runtime and selected mode with `caveman setup` and `caveman status`. A plain `codex` launch is not proof that local proxy compression is active; use the Caveman launcher or the supported native setup documented for the installed version.

## Integration with GitHub Copilot in VS Code

Caveman supports GitHub Copilot, but the VS Code integration is not identical to the Codex proxy integration.

### Repository-wide instructions (recommended simple setup)

From the root of the repository, run:

```bash
npx -y github:JuliusBrussee/caveman -- --only copilot --with-init
```

On npm 12 or newer, add `--allow-git=root` after `npx` if npm blocks Git dependencies:

```bash
npx --allow-git=root -y github:JuliusBrussee/caveman -- --only copilot --with-init
```

This installs the Caveman skill and writes Copilot's repository-wide instruction file at `.github/copilot-instructions.md`. The installer also adds corresponding instruction files for several other supported agents, including `AGENTS.md`, Cursor, Windsurf and Cline. Review the generated files and commit only the ones appropriate for the project.

This route influences Copilot through instructions: it encourages concise responses while preserving technical details. It is **not** the same as routing Copilot's VS Code model requests through Caveman's local compression proxy. The current documented VS Code path is repository-wide instructions; the automatic session-hook path is documented for Copilot CLI, not established as a VS Code proxy integration.

### VS Code agent plugin option

VS Code can also install the repository's Claude-format agent plugin:

1. Enable the `chat.plugins.enabled` setting in VS Code.
2. Open the Command Palette and run **Chat: Install Plugin From Source**.
3. Enter `https://github.com/JuliusBrussee/caveman`.
4. In Copilot Chat, select `caveman` from the `/` menu or ask for “caveman mode”.

The upstream project currently describes this as a skills-only path with no automatic start. Its documentation also says this route has not yet been tested end to end. For persistent repository-wide behavior, use `--with-init` instead.

## Caveman Cloud

[Caveman Cloud](https://docs.caveman.so/cloud) is the hosted and self-hosted platform for running production agents. It addresses a broader problem than shortening a coding assistant's context:

- **Agent deployment:** package an agent from an `AGENT.md` folder or code, deploy immutable revisions, run sessions and roll back.
- **Sandboxes:** run code and browser or desktop workloads in isolated microVMs. The platform describes these as zero-credential sandboxes, so provider secrets do not need to be placed inside the VM.
- **Model gateway:** route requests to multiple model providers through one endpoint, using Caveman-managed credits or bring-your-own keys (BYOK).
- **Observability:** inspect traces, token counts, latency, costs, model choices and optimization outcomes.
- **Evaluations:** run task-specific evals against real workloads and use quality gates before deploying optimizations.
- **Connectors and workflows:** connect MCP services, secrets, shared drives and durable workflows.

Cloud has a separate CLI, `cvm`, and a separate account/project setup. To connect a coding agent such as Codex or VS Code to the Cloud tools over MCP, the documented quick setup is:

```bash
npx -y @caveman-ai/cloud setup
```

This signs in, binds a project, installs Cloud skills and registers the `caveman-cloud` MCP server in supported coding agents, including Codex and VS Code. The MCP connection lets the agent inspect traces, run permitted Cloud operations and manage evaluations. **MCP access alone does not route the coding agent's own model traffic through the Cloud gateway.** To measure the agent's own model usage in Cloud, separately configure gateway routing using the Cloud connection instructions or the local Caveman CLI wrapper.

A minimal Cloud agent deployment example from the official quickstart is:

```bash
cvm agent init pr-reviewer ./my-agent
cvm deploy ./my-agent --budget 2
cvm run pr-reviewer "Review the latest PR diff"
```

Cloud is optional for local compression. You can use the local skill, CLI, Engine and recovery tools without creating a Caveman Cloud account.

## Installation choices at a glance

| Goal | Install / run | What it gives you |
| --- | --- | --- |
| Concise responses only | `npx skills add JuliusBrussee/caveman -g` | Response skill; no proxy compression. |
| Codex style integration | `npx -y github:JuliusBrussee/caveman -- --only codex` | Codex skill and session-start hook. |
| Codex local input compression | `npm install -g @caveman-ai/cli`, then `caveman setup --install` and `caveman codex` | Local proxy and Engine for supported Codex traffic. |
| Copilot in VS Code | `npx -y github:JuliusBrussee/caveman -- --only copilot --with-init` | Repository-wide Copilot instructions; not a local proxy route. |
| Cloud tools in Codex / VS Code | `npx -y @caveman-ai/cloud setup` | Cloud MCP, skills and project connection. |
| Deploy an agent to Cloud | `cvm agent init`, `cvm deploy`, `cvm run` | Hosted or customer-managed agent deployment. |

The Caveman project also publishes a unified installer for supported agents on macOS, Linux, WSL, Git Bash and Windows PowerShell. Review the current installation page before using its one-line shell installer, because release tags and supported integrations can change.

## What results does it deliver?

Published benchmarks show meaningful reductions on some workloads, but the figures measure different things and should not be combined into a universal savings promise.

| Test | Published result | How to interpret it |
| --- | --- | --- |
| Caveman 5.0 whole Claude Code sessions | 42.9% lower session cost; 16.3% fewer input tokens; 57.2% fewer cache writes. 32 of 32 tasks passed; zero cache busts. | A controlled 32-task coding/operations workload using Sonnet 5.5 and `trim-2` plus cache-safe folding. Not a guarantee for every user's monthly bill. |
| CaveBench local wrap | 33.2% fewer provider-reported input tokens across 18 paired runs; all 18 exact-answer checks passed. | Six deterministic log, JSON, CSV, test-output, YAML and HTML workloads. One HTML case grew by 9.9%, showing that not every payload compresses. |
| Per-file Engine simulation | 82.4% fewer estimated tokens across six fixtures. | Local `o200k_base` estimates without a model call; not a provider invoice or end-to-end session saving. |
| Caveman Harness vs Codex on Terminal-Bench 4 | 21% lower cost per solved task ($1.21 vs $1.52); both solved 90 of 192 runs. | A separate harness comparison using GPT-6.1 Sol at public list prices, not a direct measurement of Copilot or a promise that wrapping Codex alone yields 21%. |
| JetBrains third-party evaluation of output brevity | 8.5% output-token reduction across 86 paired coding tasks; no measurable quality loss reported (`p = 0.82`). | Evaluates the concise-output layer, not the full input-compression proxy. |

The strongest use case is repeated, large tool output in multi-turn agent sessions. Savings may be small or negative for short prompts, already compact inputs, unsupported formats or tasks dominated by generated output. Measure your own workload with provider usage data or paired runs, and check task quality as well as token counts.

## Privacy and security considerations

- **Local mode:** the proxy sends requests to the model provider you configure. Recovery data is stored locally by default. Treat the local recovery store as sensitive because it can contain original prompts, files and tool output.
- **Cloud mode:** when traffic passes through the Cloud gateway, Cloud necessarily receives the request and response content needed to proxy it. The Cloud documentation distinguishes metadata from payload storage; payload storage is enabled by default according to its current privacy page, while metadata is retained even when payload storage is disabled. Review the organisation's retention, training-use and replay-consent settings before sending private code or prompts.
- **Credentials:** do not commit provider keys, Cloud API keys or gateway credentials. Keep them in environment variables or a secret manager.
- **Review generated configuration:** hooks, skills, agent instructions and MCP permissions can affect what an agent does. Inspect installer changes, grant least privilege and verify the actual active route before assuming compression or telemetry is enabled.

## Sources and further reading

- [Caveman repository and releases](https://github.com/JuliusBrussee/caveman)
- [Caveman installation guide](https://docs.caveman.so/caveman/installation)
- [Caveman agent wrapping](https://docs.caveman.so/caveman/agent-wrapping)
- [Caveman Engine architecture](https://github.com/JuliusBrussee/caveman/blob/main/engine/README.md)
- [Caveman benchmark methodology and results](https://docs.caveman.so/caveman/benchmarks)
- [Caveman Cloud overview](https://docs.caveman.so/cloud)
- [Caveman Cloud coding-agent setup](https://docs.caveman.so/guides/connect-coding-agent)
- [Caveman Cloud data and privacy](https://docs.caveman.so/concepts/data-and-privacy)
