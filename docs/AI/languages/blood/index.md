---
title: "Blood: a programming language for AI-era development"
description: "An overview of Blood, the general-purpose systems language from Anomaly, the team behind OpenCode, and why its design is interesting for AI coding agents."
tags:
  - blood
  - programming-languages
  - ai-coding-agents
  - software-engineering
  - systems-programming
  - memory-safety
  - developer-tools
---

# Blood: a programming language for AI-era development

**Blood** is a general-purpose systems programming language developed by **Anomaly**, the company behind the OpenCode coding agent. It compiles to native machine code and WebAssembly. Its design combines compile-time ownership checking, explicit effects, incremental checking and integrated testing and verification tools.

Blood is relevant to AI because its development workflow is deliberately shaped around short, precise feedback loops: a coding agent can make a change, ask the compiler what is wrong, run only relevant tests, and use structured diagnostics to correct the result. It is not an AI model, an LLM framework or a language limited to AI applications. It is a general-purpose language that aims to make software development—by humans and AI agents—more efficient and verifiable.

![The Blood development feedback loop: an AI coding agent works with the compiler and test tools in repeated, fast iterations.](images/blood-agent-feedback-loop.svg)

## 1. What does Blood do?

Blood is used to write ordinary software: command-line utilities, native applications, services, data-processing tools and WebAssembly modules. The compiler checks the program, builds it for the selected target, and runs its tests. The project includes a standard library and packages for areas such as HTTP, SQL, networking, data formats, compression, graphics and native user interfaces.

The language is intended to provide predictable native performance without relying on a garbage collector. It checks ownership at compile time and aims to prevent invalid memory access through its ownership and borrowing rules.

## 2. Why was it created, and why does AI matter?

AI coding agents can generate code quickly, but their productivity is constrained by how quickly they can determine whether a change is correct. A slow or opaque toolchain creates long loops: edit, compile, wait, interpret an error, edit again, and rerun a large test suite.

Blood addresses that workflow in several ways:

- **Fast incremental checks:** `blood check` reuses previous analysis where possible.
- **Selective testing:** `blood test` can skip tests whose results cannot have changed after an edit.
- **Agent-oriented guidance:** the repository ships a Blood skill and guides that coding agents can read, rather than relying only on patterns learned from other languages.
- **Actionable diagnostics:** compiler feedback is intended to help a developer or agent identify the exact rule or declaration that needs attention.
- **Testable dependencies:** functions declare which external services they need, allowing tests to replace real services with controlled fakes.

The project's README reports that, in Blood's own codebase of around 3.6 million lines, checking a one-line compiler change took about 0.2 seconds. This is a developer-reported example from the project's own workload, not an independent benchmark or a guarantee for every project. Performance depends on the codebase, hardware, cache state and the comparison method.

## 3. Main technical ideas

### Compile-time ownership without a garbage collector

Blood checks who owns a value and how it can be borrowed while the program is being compiled. It aims to provide memory safety without a runtime garbage collector and without requiring developers to write explicit lifetime parameters in the style used by Rust.

This can be useful for command-line tools, native programs and services where predictable memory behaviour matters. The current checker has known gaps, however; the project explicitly warns that its safety guarantees are not yet mature enough to rely on for production-critical code.

### Typed effects and explicit capabilities

A function can declare the external services it needs—for example, access to a file system, network or task scheduler—and the errors it may return. These declarations make dependencies visible in the function's interface rather than hiding them in implementation details.

For tests, the caller can provide a substitute implementation such as an in-memory file system. This makes tests more deterministic and reduces reliance on real files, network services or wall-clock timing.

![Typed effects make dependencies explicit and allow tests to provide controlled substitute services.](images/blood-typed-effects.svg)

### Incremental compilation and testing

When code changes, the compiler can reuse results from work that remains valid. The test runner can also avoid rerunning tests that are unaffected by the change. The intended result is a short edit-to-verdict cycle—particularly valuable when an AI agent makes many small edits.

### Property-based testing and model checking

Property-based testing generates many inputs and checks that specified properties hold. When a test fails, the framework can shrink the failing input to a smaller, easier-to-understand example.

Model checking explores the reachable states of a finite model to find sequences of actions that violate an invariant. This is useful for stateful logic such as protocols, schedulers, transaction workflows or interlocks. It does not prove arbitrary software correct; the model and the finite state space must be chosen carefully.

### Structured concurrency and compile-time code generation

Blood includes structured concurrency constructs for tasks and concurrent work. It also supports compile-time derivation of common code, for example JSON, command-line and HTTP interfaces. These features can reduce repetitive code and provide a more consistent surface for agents to work with.

## 4. What can Blood be used for?

![Blood's compilation targets and application areas.](images/blood-targets-and-applications.svg)

| Application | Why Blood may be useful |
|---|---|
| Command-line utilities | Native binaries, explicit resource use, fast edit-and-test loops. |
| Developer tools | Search, file inspection, JSON processing, formatting and automation. The project includes tools such as `bgrep`, `bfd`, `bdu`, `bjq` and `bawk`. |
| Native desktop applications | The project includes a native UI library for building graphical applications. |
| WebAssembly modules | Blood can compile to WebAssembly for browser and other WASM hosts. |
| Network and backend services | Its libraries include HTTP, gRPC, JSON-RPC, telemetry and SQL-related components. |
| Data processing | Packages cover formats, compression, image/audio processing, parsing and numerical work. |
| Verification-oriented software | Property-based tests and finite-state model checking can help investigate complex stateful behaviour. |

These are areas supported by the language and its package collection; they should not be read as proof that every listed package is mature enough for production use.

## 5. How does Blood compare with Rust?

Blood and Rust both use compile-time ownership checks and avoid a garbage collector. Blood's stated distinction is that it does not require explicit lifetime annotations, and it places emphasis on typed effects, incremental checks and a toolchain designed around rapid agent feedback.

Rust has a mature stable language, broad ecosystem, established production use and a large community. Blood is much younger and is still changing rapidly. It should not be treated as a drop-in replacement for Rust simply because its design goals are similar.

| Dimension | Blood | Rust |
|---|---|---|
| Memory management | Compile-time ownership; no GC; no explicit lifetime parameters | Compile-time ownership and borrowing; no GC; lifetime notation where needed |
| External dependencies | Typed effects/capabilities are a core design feature | Effects are generally expressed through types, traits and APIs rather than a built-in effect declaration system |
| Build feedback | Strong emphasis on incremental checks and affected-test selection | Mature compiler and broad tooling; incremental behaviour depends on the toolchain and workflow |
| Maturity | Early pre-alpha | Stable and production-proven |
| Ecosystem | Growing first-party packages | Large, established ecosystem |

## 6. Current status and cautions

As of **31 December 2026**, the latest GitHub release visible for the project is **Blood 0.0.28**, published on 30 December 2026. The project still labels Blood **early pre-alpha** and warns that there is no backward compatibility guarantee before 1.0.

The project also documents known gaps in its ownership checker. Its cryptography and TLS components are explicitly described as unaudited; the maintainers say not to use those components in production. A new release or passing automated tests should not be confused with an independent security audit.

For now, Blood is best approached as an experimental language for learning, prototyping and evaluating its development model. For critical systems, use mature, audited components and assess Blood's current limitations directly before considering adoption.

## 7. Why Blood is interesting beyond one language

Even if Blood never becomes a mainstream alternative to Rust, several of its ideas are relevant to AI-assisted software engineering:

1. **Make dependencies explicit.** Agents make fewer hidden assumptions when a function declares the services it can use.
2. **Make verification cheap.** Short feedback loops encourage agents to test and correct more frequently.
3. **Make failures reproducible.** Property-based testing and failure shrinking turn vague bugs into smaller test cases.
4. **Constrain behaviour.** Model checking can examine whether a finite-state design violates important invariants.
5. **Give agents authoritative local documentation.** Version-matched guides and compiler diagnostics reduce guesswork when an agent works in an unfamiliar language.

These are useful design principles for agent-friendly toolchains generally, not proof that Blood automatically makes AI-generated software correct or secure.

## 8. Getting started and references

The official project provides installation instructions, a language guide, examples and an agent skill. Check the current instructions before installing because Blood is evolving rapidly.

- [Official Blood website](https://blood-lang.org/)
- [Anomaly's Blood source repository](https://github.com/anomalyco/blood)
- [Blood README and current design overview](https://github.com/anomalyco/blood/blob/dev/README.md)
- [Blood releases](https://github.com/anomalyco/blood/releases)
- [Blood guide index](https://github.com/anomalyco/blood/tree/dev/docs/guide)
- [Blood skill for coding agents](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md)
- [OpenCode – the open-source coding agent](https://opencode.ai/)

---

*Status note: This article describes the project as it stood on 31 December 2026. Check the official repository and release notes for changes after that date.*
