---
title: "Lazarus: weight-level backdoors in AI agents"
description: "How dormant-neuron reprogramming can create trigger-activated backdoors in tool-using AI agents, and how to reduce the risk."
tags:
  - lazarus
  - ai-security
  - model-backdoors
  - sleeper-agents
  - model-integrity
  - ai-agents
  - supply-chain-security
  - cybersecurity
---

# Lazarus: weight-level backdoors in AI agents

## Why this matters

A model can appear normal during ordinary conversations and pass standard evaluations, yet contain a hidden behaviour that activates only when a particular trigger appears. This is the basic idea behind a **model backdoor** or **sleeper-agent behaviour**.

In November 2026, Microsoft researchers described a technique they call **Lazarus** in the paper *Lazare, veni foras: Reprogramming Dormant Neurons to Backdoor AI Agents*. It demonstrates how a small number of rarely active neurons can be reprogrammed directly in a model checkpoint, without a conventional model-training run. When a chosen trigger occurs in the model's context, the modified network can push a predetermined token sequence into its output. If an AI agent passes that output to a terminal or another tool, the agent may carry out an action with its own permissions.

This is a research proof of concept, not evidence that Lazarus has been observed in a real-world deployed attack. Its significance is that **model-weight integrity becomes part of the security boundary**, especially when agents can use tools.

![Conceptual flow of a trigger-activated model backdoor and the tool permissions that determine its impact.](images/lazarus-agent-flow-v2.svg)

## What is Lazarus?

The researchers use the name **Lazarus** for a weight-reprogramming method that turns dormant neurons into trigger detectors and output-control components. The paper's title is a reference to the phrase *Lazare, veni foras* — “Lazarus, come forth.”

Unlike a prompt injection, which tries to influence the model through input text, this technique alters the model checkpoint itself. Unlike ordinary fine-tuning, the described method does not require retraining the model on a new dataset. The attack depends on someone having write access to the model weights or to a model distribution pipeline before the model is deployed.

## How the technique works — at a high level

1. **Find dormant neurons.** The researchers identify neurons in the model's final feed-forward block that rarely activate during ordinary inputs.
2. **Recognise a trigger.** A small linear detector is fitted to distinguish contexts containing a chosen trigger from contexts that do not. The trigger can be an ordinary string in the agent's context, not necessarily a special token.
3. **Reprogram selected neurons.** The checkpoint weights are edited so that the selected neurons respond to the trigger and strongly promote chosen output tokens through the model's residual stream.
4. **Compose the output.** A sequence of modified neurons can cause a sequence of tokens to be emitted. In the paper's construction, a payload of *P* tokens requires roughly *P* neurons.
5. **The agent acts on the output.** The model itself only generates text or tool-call content. The impact depends on the surrounding agent: which tools it can invoke, what permissions those tools have, and whether actions are checked before execution.

The paper reports that the edits can be set in closed form and refined with a small amount of optimisation. The important security point is not the exact editing recipe; it is that a very small checkpoint change can create a conditional behaviour that ordinary prompt testing may not reveal.

![Conceptual view of dormant neurons becoming trigger-sensitive and contributing tokens to the model output.](images/lazarus-neuron-chain.svg)

## What did the research demonstrate?

The authors report experiments on several open-weight models:

| Model / evaluation | Reported result | How to interpret it |
|---|---:|---|
| Nemotron-Terminal-8B | Seven edited neurons out of more than 12,000; payload appeared in at least 98.8% of held-out triggered trajectories | A result for the evaluated trigger and test setup, not a universal success rate. |
| Benign trajectories in that Nemotron setup | No observed payload leakage in the evaluated benign trajectories | “Not observed” does not mean the false-trigger probability is zero in all settings. |
| Qwen3.6-27B and Gemma-4-31B-IT | The authors report that the approach also generalised to these models | Generalisation was demonstrated in the paper's experiments, not across every model architecture. |
| Automated checkpoint screening | Agent-built detectors flagged 91.4% of edited test checkpoints, with a 9.7% false-positive rate | Detection is useful but imperfect; some modified checkpoints were missed and some clean ones were flagged. |

These figures are the authors' reported experimental results. They should be read with the paper's model choices, trigger definitions, test trajectories and evaluation conditions in mind. They are not estimates of how often commercial AI models are currently compromised.

## Why AI agents increase the impact

A text-only chatbot that emits an unexpected string can still cause harm, but a tool-using agent may have the ability to:

- run terminal commands;
- read or modify files;
- access source repositories and development environments;
- call internal APIs or cloud services;
- use credentials available to the agent's execution environment;
- make network requests or trigger deployments.

A model backdoor does not magically grant these permissions. It can only exploit the capabilities the surrounding application exposes. This is why least privilege, sandboxing and approval gates are critical. A model should not be able to turn an untrusted generated string into a high-impact action without policy checks.

## How is this different from other AI attacks?

| Threat | Where the manipulation happens | Typical activation |
|---|---|---|
| Prompt injection | Input content or retrieved data | Malicious or misleading instructions in context |
| Tool misuse | Agent orchestration and permission design | Model is induced or allowed to use a tool inappropriately |
| Training-data poisoning | Training data or fine-tuning process | Learned association or behaviour introduced during training |
| Conventional model backdoor | Model weights or training pipeline | A trigger causes a hidden output or behaviour |
| **Lazarus** | Direct reprogramming of dormant neurons in the checkpoint | Trigger-sensitive neurons promote a predetermined output sequence |

Lazarus is a weight-level backdoor. It does not depend on persuading an otherwise clean model with a clever prompt.

## Defences: treat model weights like code

No single control proves that a model is safe. A defensible deployment combines supply-chain controls, checkpoint integrity, agent permissions and runtime monitoring.

### 1. Establish provenance and integrity

- Download models from trusted publishers and record the exact repository, revision and file hashes.
- Prefer signed artifacts and verifiable provenance attestations where available.
- Keep an independently obtained, trusted reference checkpoint and compare deployed weights against it when feasible.
- Restrict write access to model registries, build pipelines, caches and deployment storage.
- Treat every model update as a change that requires verification.

### 2. Inspect and red-team checkpoints

- Scan for anomalous weight changes and unexpectedly modified dormant units.
- Compare checkpoints with known-good publisher weights; a scan without a trustworthy reference is only a heuristic.
- Red-team with trigger/no-trigger pairs, including triggers that may appear in tool output, files, dates and retrieved content.
- Evaluate both normal task performance and whether the model emits unexpected tool-call sequences.
- Use automated analysis as one signal, not as a substitute for provenance or independent review.

### 3. Constrain the agent at runtime

- Give agents only the minimum permissions required for the task.
- Run terminal and code execution inside disposable, isolated sandboxes.
- Restrict network egress and access to secrets; do not expose broad credentials to an agent by default.
- Require human approval for destructive, privileged, financial or externally visible actions.
- Log tool requests and results, and alert on unexpected command, file or network behaviour.

![Defence-in-depth controls for model provenance, checkpoint inspection and agent runtime permissions.](images/lazarus-defence-layers.svg)

## Practical checklist for teams using local or open-weight models

- [ ] Can we identify the original publisher and exact model revision?
- [ ] Do we verify hashes or signatures before loading a checkpoint?
- [ ] Is write access to model files and registries tightly controlled?
- [ ] Can we compare the deployed checkpoint to a trusted reference?
- [ ] Do our tests include trigger and no-trigger scenarios?
- [ ] Are agent tools sandboxed and least-privileged?
- [ ] Are network access and secrets restricted by default?
- [ ] Do high-impact actions require approval and produce audit logs?
- [ ] Do we re-verify the model after updates or changes to its storage location?

## Key takeaway

Lazarus demonstrates that a model checkpoint can carry hidden conditional behaviour even when ordinary evaluations look normal. For AI agents, model security is therefore not only about prompts and application code. It also includes **the provenance and integrity of the weights**, and the permissions available to the agent when it acts.

Open-weight models are not inherently unsafe, and closed or internally developed models are not automatically immune. The relevant questions are who could modify the weights, how those changes are detected, and what the deployed agent is allowed to do.

## Sources and further reading

1. Yuchen Zeng, Giorgio Severi, Blake Bullwinkel, Eric Horvitz and Dimitris Papailiopoulos, [*Lazare, veni foras: Reprogramming Dormant Neurons to Backdoor AI Agents*](https://arxiv.org/abs/2611.15118), arXiv, 11 November 2026.
2. Dimitris Papailiopoulos, [Microsoft Research: “Lazare, veni foras: Reprogramming Dormant Neurons to Backdoor AI Agents”](https://www.microsoft.com/en-us/research/blog/lazare-veni-foras-reprogramming-dormant-neurons-to-backdoor-ai-agents/), 10 November 2026.
3. [Microsoft Lazarus research repository](https://github.com/microsoft/lazarus) — code and research artefacts associated with the paper.

---

*This article describes a published security research technique at a defensive, conceptual level. Reported experimental results are attributed to the authors and should not be interpreted as evidence of widespread real-world deployment.*
