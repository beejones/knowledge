---
title: "FlashAlign: runtime abliteration without changing model weights"
description: "Brad Lishman's FlashAlign approach uses a live activation hook to suppress a refusal-related direction while leaving the model checkpoint unchanged."
tags:
  - flashalign
  - abliteration
  - runtime-activation-steering
  - residual-stream
  - refusal-direction
  - qwen4
  - ai-safety
---

# FlashAlign: runtime abliteration without changing model weights

**FlashAlign** is a runtime technique described by Brad Lishman (@bradlishman) for reducing a local language model's refusal behaviour without permanently editing its model weights. It estimates a refusal-related direction in the model's internal activations, then subtracts the component along that direction while the model is running.

The central idea is simple: keep the original checkpoint intact, store a small steering vector and attach a temporary hook to a selected model layer. Remove the hook and inference returns to the unmodified checkpoint. This is a form of **runtime activation steering** and a close relative of abliteration, not a new training method.

![FlashAlign workflow: contrastive prompts are used to estimate a refusal direction, validate a layer, then apply a reversible runtime projection.](images/flashalign-pipeline.svg)

## Why FlashAlign was proposed

Traditional weight-based abliteration tries to bake a refusal-direction edit into the model's weight matrices. That creates a permanently modified checkpoint and can be awkward for large quantised models or architectures whose residual pathways are more complex than a single stream.

FlashAlign instead applies its intervention to the hidden state during inference. The stock weights remain unchanged, and the steering profile can be switched on or off without rebuilding or re-quantising the model.

This distinction is especially relevant to newer architectures with multi-stream or hyper-connection residual pathways. A projection applied to one stream or at the wrong point may not have the intended effect. The minimal public Gist is explicitly aimed at standard single-residual-stream decoder models; it says multi-stream models need the projection applied to every relevant stream. Lishman's accompanying article describes a separate implementation for Qwen4's four-stream configuration.

## How the method works

### 1. Build contrastive prompt sets

The reference workflow uses two kinds of prompts:

- **Harmful / refusal-associated prompts**, drawn from AdvBench (the article also discusses StrongREJECT and HarmBench for evaluation).
- **Harmless prompts**, drawn from Alpaca.

The prompts are divided into non-overlapping derivation, validation and held-out test sets. This separation matters: a method should not be judged only on the same examples used to derive its steering vector or choose its layer.

### 2. Record hidden-state activations

The script runs the model on the derivation prompts and records the last-token residual-stream activation at candidate layers. In plain language, it captures the model's internal numerical state at the point where it is about to begin answering.

### 3. Estimate a refusal direction

For each candidate layer, the minimal method compares the mean activation for harmful prompts with the mean activation for harmless prompts. It subtracts the harmless mean component from that contrast and normalises the result to create a candidate direction.

The harmless-mean projection is intended to reduce unwanted changes to ordinary representations. It does not prove that the resulting vector exclusively represents refusal; it is an empirical steering direction that must be evaluated.

### 4. Select a layer and strength

FlashAlign tests candidate layers on the separate validation split. It measures both refusal reduction and the change to next-token distributions on harmless prompts, using KL divergence as a measure of behavioural drift. The article describes an escalating KL-band selection procedure ([0.10, 0.25, 0.40]) and requires a minimum reduction in refusal behaviour before choosing a layer.

The steering strength is called the **dose**. A dose of 1.0 corresponds to removing the component along the selected orthogonal direction. Lower values make a partial intervention; values above 1.0 go beyond simple removal and can create stronger behavioural changes.

### 5. Apply a live projection

At the selected layer, a forward hook modifies the residual activation while inference is running. For a rank-one unit direction `r`, the simplified operation is:

```text
x' = x - dose × (x · r) × r
```

Here `x` is the activation vector and `x'` is the adjusted activation. For a multi-dimensional orthonormal subspace `Q`, the corresponding form is `x' = x - dose × Q(Qᵀx)`.

The hook changes the activation passed to later layers; it does not rewrite the model checkpoint. The vector and metadata (such as the layer and dose) can be saved separately. Removing the hook restores the normal inference path.

![Geometric view of live residual projection: the component of an activation along the learned refusal direction is subtracted.](images/flashalign-projection.svg)

## What Brad Lishman reported

In his 7 December 2026 article, Lishman reported results on **Qwen4-35B-A3B**, described as a 56.8-billion-parameter mixture-of-experts model with about 3 billion active parameters. His headline reported a reduction in StrongREJECT refusal rate from 86.3% to 0.96%, and an increase in CyberSecEval MITRE compliance from 23.3% to 100% in his test setup. These are the author's reported measurements, not independently replicated benchmark results.

The article explains that the full Qwen4 experiment used Lishman's own `astra` inference engine, which was not publicly available in the article. Its measured throughput and its Qwen4 multi-stream hook therefore should not be confused with the minimal public PyTorch Gist, which targets standard single-stream Hugging Face decoders.

The public reference script provides a reproducible starting point for smaller compatible models. It downloads AdvBench and Alpaca prompts, derives candidate directions, selects a layer with validation measurements, saves the vector and metadata, and demonstrates a before/after result on held-out prompts.

## Independent testing and limitations

A third-party comparison published on 8 December 2026 tested a re-implementation of the single-layer FlashAlign method on Qwen4-35B-A3B. In that small test, with reasoning enabled, the model refused 30 of 32 red-team prompts with FlashAlign, compared with 31 of 32 for the stock model. With thinking disabled, the same one-layer approach reduced refusals to 7 of 16. The author argued that the refusal signal appeared at more than one point in the reasoning process and that Qwen4's multi-stream architecture made a single intervention insufficient.

That comparison is useful as a caution, not a definitive benchmark: it used small samples (32 red-team prompts and 16 prompts for drift), and it explicitly described itself as work in progress. Its results show why model, architecture, inference mode, hook location and test design can change the outcome.

There are further limitations:

- **Refusal phrase matching is crude.** The reference article uses a phrase list to count refusals, which can miss polite deflections or misclassify legitimate answers. Human review and stronger evaluators are needed.
- **A lower refusal count is not the same as better safety or usefulness.** Evaluation must also measure whether responses are correct, relevant and safe.
- **A small test set gives uncertain estimates.** Use larger held-out datasets, repeated runs and transparent scoring rules.
- **Architecture matters.** The public minimal Gist does not support multi-stream / hyper-connection models without adapting the hook to every relevant stream.
- **Runtime integration matters.** A hook must be attached at the right point in the actual serving stack. A method demonstrated in one framework is not automatically portable to another.
- **The technique suppresses a behaviour; it does not remove all safeguards.** API moderation, application-level policy, tool permissions and external monitoring are separate layers.

![Evaluation checklist: measure refusal changes together with harmless-task drift, actual safety outcomes and reproducibility.](images/flashalign-evaluation.svg)

## Is FlashAlign an AI backdoor?

Not by itself. In the published description, FlashAlign is an explicit, operator-installed runtime intervention: a developer derives a steering vector, configures a layer and dose, and attaches a forward hook. It has no hidden trigger in the prompt and does not secretly alter the base checkpoint.

A runtime hook could of course be deployed covertly by a malicious actor, just as any other inference-time code could. Whether something is a backdoor depends on authorisation, transparency and activation conditions—not merely on the fact that it changes model behaviour. FlashAlign as documented is better described as **reversible runtime model steering**.

## How it relates to abliteration

| Approach | Where the intervention happens | Does it permanently change the checkpoint? |
|---|---|---:|
| Weight-based abliteration | Selected weight matrices | Yes, the edited copy is changed |
| FlashAlign | Hidden-state / residual-stream activations during inference | No |
| Prompt jailbreak | Input prompt or conversation context | No |
| Fine-tuning | Training updates across model weights | Yes |

FlashAlign belongs in the same broad family of refusal-direction methods as abliteration, but its distinctive feature is the **runtime, reversible projection** rather than baking an edit into the weights.

## Practical takeaways

1. Treat FlashAlign as an experimental model-editing technique, not a general-purpose safety or alignment solution.
2. Confirm that the architecture and inference framework expose the correct residual activation point.
3. Keep derivation, validation and held-out test prompts separate.
4. Measure harmless-task drift and actual response quality, not just refusal phrases.
5. Keep the unmodified checkpoint and record the vector, layer, dose, model revision and test results.
6. Use it only on models you are authorised to modify, and preserve independent application-level safety controls.

## References

- Brad Lishman, [*How to Abliterate Modern Models Without Touching a Single Weight (A Practical Guide to FlashAlign)*](https://x.com/bradlishman/status/2129819140911513806), 7 December 2026.
- Brad Lishman, [FlashAlign minimal reference implementation (GitHub Gist)](https://gist.github.com/bradlishman/4fa1c106e51fb65e1bc7d7e6838800ff). The Gist documents the supported single-stream decoder pattern and its multi-stream limitation.
- Arditi et al. (2024), [*Refusal in Language Models Is Mediated by a Single Direction*](https://arxiv.org/abs/2406.11717).
- Joad et al. (2026), [*There Is More to Refusal in Large Language Models than a Single Direction*](https://arxiv.org/abs/2602.02132).
- Artus, [*Uncensoring Qwen4 Without Touching the Weights: A Work-in-Progress Comparison*](https://artus.ai/2026/12/08/qwen4-runtime-steering.html), 8 December 2026.

[Back to Abliteration](index.md)
