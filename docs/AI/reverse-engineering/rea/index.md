---
title: "REA: Reverse Engineer Anything"
description: "An open-source toolkit that gives AI coding agents evidence-based tools to inspect software from application behavior down to native binaries."
tags:
  - reverse-engineering
  - rea
  - ai-agents
  - model-context-protocol
  - software-analysis
  - binary-analysis
  - interoperability
  - software-security
---

# REA: Reverse Engineer Anything

**REA** (Reverse Engineer Anything) is an open-source toolkit that connects AI coding agents to software-inspection tools. Its purpose is straightforward: give an agent a concrete target and a specific question, let it inspect the program, and require it to support its explanation with evidence.

Project: [morluto/rea on GitHub](https://github.com/morluto/rea/) · [Official website](https://rea.tools/) · [Setup guide](https://rea.tools/get-started/)

REA is not itself a general-purpose AI model and it is not a magic decompiler. It is an orchestration and tooling layer: the connected coding agent chooses investigations, calls REA tools, examines their output and synthesizes a reasoned explanation. Depending on the target, REA can inspect source-like artifacts, disassembly, runtime behavior or recorded activity.

![REA investigation workflow: target software, agent-driven inspection, evidence and a verified explanation.](images/rea-investigation-workflow.svg)

## What problem does it solve?

When recreating a feature from an existing application, the visible interface rarely explains the complete implementation. A button may invoke several functions, a game mechanic may depend on hidden constants, or a request may be assembled by a particular module. Guessing from screenshots or behavior alone can lead to an inaccurate clone.

REA lets an AI coding agent investigate the implementation behind that behavior. For example, you can ask why a calculator's percentage key behaves differently after addition and multiplication, or how a game gradually increases its movement speed. The agent can inspect relevant code paths and calls, then describe the rule and help implement a comparable feature.

## How it works

1. **Choose a target and ask a narrow question.** Supply a local application, executable, website, Android package, firmware image or a supported recording. Ask about one concrete behavior, such as which module sends a request or how a control calculates its result.
2. **The agent plans the investigation.** Through REA's tools, it selects an appropriate analysis path and decides what to inspect next.
3. **Analysis tools collect observations.** Depending on the target, this can include functions, module relationships, decompiled code, JavaScript assets, network requests or runtime observations.
4. **The agent explains the evidence.** A useful result identifies the observations behind the conclusion and says what was not examined or remains uncertain.
5. **Reconstruct and test.** The agent can help build a compatible implementation or small reproduction. Compare it with the original program using known inputs and observed outputs.

![Evidence workflow distinguishing observations, interpretation and a tested reconstruction.](images/rea-evidence-chain.svg)

A key principle is to keep **evidence** separate from **inference**. Finding a function or instruction is an observation; concluding what the feature does is an interpretation. A reconstruction should then be checked against the original rather than accepted because the agent's explanation sounds plausible.

## What can it inspect?

The project's documentation describes support for several software categories. Exact capabilities depend on the target format, operating system and available analysis providers.

| Target | Examples of investigation |
|---|---|
| Native binaries | Entry points, functions, control flow, call relationships and decompiled logic |
| JavaScript and Electron | Bundled scripts, modules, application behavior and web assets |
| Websites | Client-side code, page behavior and recorded web activity |
| .NET assemblies | Types, methods, metadata and program structure |
| Android applications | Package contents and application components |
| Firmware | Supported embedded binaries and file structures |
| Runtime and network activity | Recorded requests, responses and selected live observations |

For deeper native analysis, REA can work with external engines such as Ghidra, Hopper, IDA or Kuna where supported. Runtime inspection may use tools such as Frida, GDB or Rizin. These are separate tools with their own platform support, licensing and setup requirements; REA does not grant a licence to commercial products.

![Analysis layers: the agent interface, REA orchestration and target-specific inspection providers.](images/rea-analysis-stack.svg)

## MCP and command-line access

REA can be used in two complementary ways:

- **MCP integration:** a compatible coding agent calls REA's analysis tools as part of an investigation. MCP is the interface between the agent and the local tool server.
- **CLI:** individual analyses can be run from a terminal and their structured evidence can be saved or reused in later steps.

The project publishes its setup tooling as the `rea-agents` npm package. The current README recommends installing Node.js, running the setup command from a trusted folder outside the project being examined, reviewing and approving the setup plan, and restarting the agent afterwards:

```bash
npx rea-agents setup
```

Follow the [official installation guide](https://rea.tools/get-started/) for supported clients, prerequisites and current options. Setup can back up existing agent configuration before making changes. Do not approve configuration changes you have not reviewed.

## Practical applications

### Rebuild a feature from an existing application

Understand the logic behind a calculator operation, editor feature, file format or user-interface control, then implement an independent version. This is useful for interoperability and for learning from software behavior without access to the original source code.

### Understand legacy software

Inspect an old executable or undocumented application to recover program structure, dependencies and behavior. This can support migration, maintenance and software preservation.

### Security research and education

Investigate binaries, application behavior and recorded network traffic in an authorized lab. REA can help an agent navigate evidence, but it does not replace a specialist's security review or establish that a program is safe.

### Games and interactive software

Recover game rules, movement parameters, calculations or file formats, then build a test implementation and compare its behavior with the original.

### Build practice environments for agents

The project also documents workflows for creating local practice environments from recorded web sessions or desktop-app interactions. These can be useful for training and evaluating agents against controlled, reproducible tasks.

## Strengths and limitations

| Strengths | Limitations and cautions |
|---|---|
| Connects coding agents to multiple analysis tools | The agent's conclusions are only as good as the evidence it obtains and interprets |
| Can work across several software formats | Not every format, architecture or platform is supported by every provider |
| Returns observations with stated limits | Static or partial runtime inspection cannot reveal every behavior |
| Offers both MCP and CLI workflows | Requires setup, compatible tools and sometimes separate analysis engines |
| Useful for reconstruction and learning | A rebuilt feature still needs independent behavioral and legal review |

REA-authored code is distributed under the **MIT License**, according to the repository. Third-party components and external analysis tools retain their own licences. Commercial tools such as IDA Pro, Hopper and JEB must be obtained and used under their vendors' terms. See the [repository licence](https://github.com/morluto/rea/blob/main/LICENSE) and [third-party notices](https://github.com/morluto/rea/blob/main/THIRD_PARTY_NOTICES.md).

## Responsible use and security

Reverse engineering is legitimate in many contexts, including analysis of software you own, security research with permission, education, interoperability and preservation. It can also violate law, contracts or privacy when directed at software or systems without authorization. Only investigate targets you own or are explicitly permitted to examine.

Treat the analysis environment as security-sensitive. Use a disposable VM or sandbox for unfamiliar binaries; avoid exposing credentials or personal data; restrict network access where appropriate; and do not let an agent execute reconstructed commands or modify a target without review. Agent-generated explanations and code should be treated as hypotheses until checked against the collected evidence.

## Where to learn more

- [REA source code and README](https://github.com/morluto/rea/)
- [Official getting-started guide](https://rea.tools/get-started/)
- [How REA works](https://rea.tools/)
- [Supported targets and requirements](https://github.com/morluto/rea/blob/main/docs/reference/supported-targets.md)
- [CLI and Evidence guide](https://github.com/morluto/rea/blob/main/docs/getting-started/cli.md)
- [MCP contracts](https://github.com/morluto/rea/blob/main/docs/reference/mcp-contracts.md)
- [MIT License](https://github.com/morluto/rea/blob/main/LICENSE)

---

*Project information checked on 31 December 2026. REA evolves quickly; consult its official documentation for current supported targets, agent clients and installation instructions.*
