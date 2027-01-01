---
title: "AI-assisted reverse engineering"
description: "Tools and methods for understanding software behavior, implementation details and binaries with AI agents."
tags:
  - reverse-engineering
  - artificial-intelligence
  - software-analysis
  - software-security
  - interoperability
---

# AI-assisted reverse engineering

AI-assisted reverse engineering combines traditional program analysis with coding agents. Instead of asking an AI to guess how an application works, the agent can use analysis tools to inspect a program, collect evidence, and explain how a feature is implemented.

The goal is to move from **observation to evidence to a tested reconstruction**. Static analysis, decompilation, runtime inspection and recorded network activity each reveal different parts of a system; none should be treated as a complete picture on its own.

## Featured tool

- [REA — Reverse Engineer Anything](rea/index.md): connect a coding agent to tools for investigating native binaries, web applications, JavaScript and Electron software, .NET assemblies, Android applications, firmware and runtime behavior.

## What to keep in mind

- Investigate software you own or are authorized to examine.
- Ask narrow, testable questions about one behavior or feature.
- Keep the original program and the investigation evidence so that conclusions can be checked.
- Distinguish observed facts from an agent's interpretation and from unresolved hypotheses.
- Respect software licences, access controls, privacy and third-party tool terms.

## Topics

<div class="grid cards" markdown>

-   [**REA: Reverse Engineer Anything**](rea/index.md)

    Project: morluto/rea on GitHub · Official website · Setup

</div>
