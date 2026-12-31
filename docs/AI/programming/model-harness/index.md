---
title: "AI model harnesses: the software around the model"
description: "What an AI or agent harness does, how its components fit together, why harness design matters, and how it differs from a model, framework and agent."
tags:
  - ai-harness
  - agent-harness
  - ai-agents
  - agent-architecture
  - context-engineering
  - tool-calling
  - ai-programming
  - software-engineering
---

# AI model harnesses: the software around the model

## What is an AI model harness?

An **AI harness** is the software surrounding a model that determines how it is used in an application. In the agent context, the more specific term **agent harness** usually means the runtime that calls the model, manages its state, handles tool requests, executes actions, feeds observations back into the next model call, and decides when the task is complete.

The model supplies learned capabilities such as language understanding, reasoning patterns and response generation. The harness supplies the operating environment: instructions, context, memory, tools, execution, control flow, permissions and observability. A model by itself does not independently open files, run a test suite, query a database or send an email; the surrounding application must provide and control those capabilities.

The terminology is still evolving. Some authors use *harness* for nearly everything around the model; others distinguish the behaviour-defining **scaffold** (instructions, tools and context) from the **harness** (the execution loop that calls the model and handles its actions). This article uses *agent harness* for the runtime and control system, while acknowledging the broader usage.

![An AI model inside an agent harness, surrounded by context, memory, tools, execution, safety and observability.](images/harness-architecture.svg)

## Model, harness and agent: what is the difference?

| Term | Meaning | Analogy |
|---|---|---|
| **Model** | The neural network that maps input to output, for example text or a structured tool-call request. | The reasoning engine |
| **Scaffold** | Instructions, tool descriptions, output formats, retrieved knowledge and context supplied to shape behaviour. | The work instructions and reference material |
| **Harness** | The runtime that invokes the model, handles tool calls, tracks state, enforces control flow and determines when to continue or stop. | The operating environment and control system |
| **Environment** | The place where actions happen: files, terminal, browser, APIs, database, container or remote computer. | The workshop |
| **Agent** | The deployed system combining a model with a harness, tools and an environment to pursue a goal. | The complete worker and its equipment |
| **Orchestrator** | A higher-level controller that coordinates multiple agents or workflows. | The team coordinator |

A useful shorthand is **agent = model + harness + access to an environment**, although real systems may split these responsibilities across several services. The same model can behave very differently in two products because their harnesses provide different context, tools, policies, memory and verification. Conversely, changing the model while keeping the harness fixed can also change the result.

## The main components of a harness

### 1. Model connection and routing

The harness connects to one or more model providers, formats requests, handles streaming and structured outputs, and may route different tasks to different models. It must handle timeouts, rate limits, retries and provider-specific differences. A tool call requested by a model is an instruction for the harness to process, not an action that the model executes by itself.

### 2. Instructions and context engineering

The harness assembles the material the model sees on each step: system instructions, the user's goal, conversation history, relevant files, retrieved information, tool descriptions, current plan and recent tool results. Since context windows are finite, it may summarise or compact older history, retrieve information on demand, and keep durable state outside the prompt.

### 3. Tools and adapters

Tools let the agent interact with external systems: file operations, shell commands, code execution, browsers, APIs, databases and specialised services. MCP is one protocol that can standardise how tools and data sources are exposed, but a harness can also use direct function calls or custom adapters. Tool schemas should be narrow and explicit; the harness validates arguments and checks permissions before dispatch.

### 4. Execution environment

The environment is where the requested work takes place. It might be the user's computer, a Docker container, a remote sandbox, a browser session, a serverless runtime or a collection of APIs. The environment is conceptually distinct from the harness: the harness decides and coordinates what should run; the environment provides the resources in which it runs. Some products host both together, while others keep them separate.

### 5. Control loop and task state

An agent normally works in a loop: prepare context, call the model, interpret its response, execute an approved tool, observe the result, update task state and continue. The harness imposes iteration limits, timeouts, stop conditions, retry rules and cancellation. It can maintain a plan or checklist so a long task does not depend entirely on the model remembering every detail in the prompt.

### 6. Memory and persistence

Short-term state includes the current conversation, plan, tool results and intermediate outputs. Longer-term memory may store user preferences, project facts or reusable knowledge between sessions. Memory should be scoped, inspectable and governed by retention and privacy rules; persistence is not the same as model training or changing the model's weights.

### 7. Safety, permissions and approvals

The harness is a critical enforcement point. It can limit file access, isolate shell execution, restrict network egress, protect secrets, apply per-tool permissions and require human approval for destructive or externally visible actions. The model can propose an action, but policy should decide whether it is allowed. Prompt instructions alone are not a security boundary.

### 8. Observability, tracing and evaluation

A reliable harness records what happened: model calls, tool arguments, results, errors, retries, approvals, latency and resource use. Evaluations test complete task outcomes, not only whether a model's final text sounds convincing. Traces help explain failures; repeatable evals help determine whether a change to the model, prompt, tool or harness actually improved the system.

![The agent harness execution loop: context, model decision, policy check, tool execution, observation and verification.](images/harness-execution-loop.svg)

## A practical example: fixing a failing software test

Imagine asking a coding agent: *Find why the checkout test fails, fix the bug and verify the change.*

1. **Receive the goal.** The harness creates a session and loads repository instructions and relevant context.
2. **Inspect.** The model requests file-search or read tools. The harness checks the requested paths and returns the results.
3. **Plan.** The model proposes a small sequence of investigation and implementation steps. The harness records the plan and may require confirmation for risky actions.
4. **Edit.** The model requests a file change. The harness applies it in the permitted workspace and records the diff.
5. **Test.** The model requests a test command. The harness runs it in a sandbox or controlled environment and captures output, exit code and logs.
6. **React to feedback.** If the test fails, the result is added to context and the loop continues within retry and time limits.
7. **Verify and report.** The harness checks the final state, gathers the diff and test results, then returns a summary of what changed and what was verified.

The model does the language-based reasoning. The harness makes the work executable, iterative, observable and bounded. Without the harness, the model could suggest a fix, but it would not itself inspect the actual repository, run the tests or prove that the patch works.

## Why harness design matters

### The harness changes the effective capability

A model's benchmark score does not fully predict how well a deployed agent will perform. Tool quality, context selection, state management, error handling and verification determine whether the system can complete a real task. Two coding products using the same model can produce different experiences because their harnesses make different engineering choices.

### Reliability comes from feedback and verification

A one-shot answer has no built-in way to discover that a command failed or a file was not actually changed. A harness can observe the real result and feed it back into the next step. This makes bounded retries, deterministic checks and independent verification important parts of agent engineering.

### Security depends on the boundary around actions

An agent with access to a terminal, browser or business API can have real-world impact. The harness should treat model output, retrieved documents, web pages and tool results as potentially untrusted. Sandboxes, least privilege, secret isolation, network controls, approval gates and audit logs reduce the impact of mistakes and prompt injection. They do not make a system risk-free.

### Cost and latency are engineering choices

A harness can reduce unnecessary model calls through caching, context selection, routing and batching. It can also make things worse if it creates excessive planning steps, tool chatter or repeated retries. The goal is not maximum autonomy; it is the simplest reliable workflow that satisfies the task.

![A defence-in-depth view of harness controls around untrusted inputs, the model, tools and the execution environment.](images/harness-security-boundaries.svg)

## Harness versus framework, scaffold and evaluation harness

- **Agent framework:** a developer library that helps construct agents, workflows and integrations. A framework may provide harness components, but the framework is not necessarily the runtime that executes a particular agent session.
- **Scaffold:** often means the instructions, tools, output schemas and context that shape the model's behaviour. Some projects use *harness* as the umbrella term for both scaffold and runtime.
- **Orchestrator:** usually coordinates multiple agents, services or workflow steps. Each agent may have its own harness.
- **Evaluation harness:** a separate use of the word. It is a test runner that presents fixed tasks or scenarios to a model or agent and scores the outcomes. It may use an agent harness to run the task, but its purpose is measurement rather than production execution.

These terms are not perfectly standardised across vendors and research communities. When comparing systems, inspect what the software actually does rather than relying only on the label.

## Examples in practice

The term appears in different product architectures:

- **Coding agents** such as Claude Code and Codex surround a model with repository access, file editing, terminal execution, context management and feedback from tests.
- **General-purpose agents** can combine model routing, persistent sessions, messaging channels, skills and tool integrations.
- **Application-hosted agents** may separate the hosted harness from the execution environment and application server. This lets a team choose a managed sandbox or connect its own infrastructure.
- **Framework-provided harnesses** package reusable capabilities such as planning, todo state, context compaction, file memory, tool approval and observability.

The exact feature set differs by product. A name such as *agent*, *copilot* or *harness* does not by itself tell you which permissions are available or where the tools run.

## Design checklist

When building or evaluating a harness, ask:

- Is the model provider replaceable, and are provider differences handled explicitly?
- Is context assembled from trusted, relevant sources and kept within a token budget?
- Are tool schemas narrow, validated and permission-checked?
- Where do commands, code and file operations execute?
- Are secrets and user data isolated from untrusted tool output?
- Are retries, loops, timeouts, costs and cancellation bounded?
- Can a human review or approve high-impact actions?
- Are traces sufficient to reconstruct what the agent actually did?
- Are task-level evaluations repeatable and based on observable outcomes?
- Can the system recover cleanly from a failed tool, interrupted session or unavailable model provider?

## Key takeaway

The model is only one part of an AI agent. **The harness determines how the model receives context, uses tools, maintains state, handles feedback and acts within limits.** As agents move from answering questions to changing files, operating applications and calling business systems, harness engineering becomes a central part of AI software engineering.

## Sources and further reading

1. Microsoft Learn, [Agent Harness](https://learn.microsoft.com/en-us/agent-framework/concepts/harness) — chat clients, pipelines, context providers, approval handling, observability and bounded looping.
2. OpenAI API documentation, [Agents API architecture](https://developers.openai.com/api/docs/guides/agents-api/architecture) — distinction between harness, execution environment and application server.
3. Google Cloud, [What is an agent harness?](https://cloud.google.com/discover/agent-harness) — runtime loop, tool invocation, state, memory and guardrails.
4. Hugging Face, [Harness, Scaffold, and the AI Agent Terms Worth Getting Right](https://github.com/huggingface/blog/blob/main/agent-glossary.md) — useful terminology distinctions and a reminder that usage varies across the field.
5. Thoughtworks, [AI Agent Harness](https://www.thoughtworks.com/insights/blog/machine-learning-and-ai/ai-agent-harness) — harness design and engineering considerations.

---

*Terminology note: this page focuses on the runtime harness for deployed agents. In other contexts, “harness” can also mean a training or evaluation environment.*
