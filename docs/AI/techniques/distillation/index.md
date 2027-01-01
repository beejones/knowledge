---
title: "Knowledge distillation"
description: "How smaller AI models learn from larger teacher models, including logits, generated examples, reasoning traces, benefits and limitations."
tags:
  - artificial-intelligence
  - machine-learning
  - knowledge-distillation
  - model-compression
  - llm-training
---

# Knowledge distillation

Knowledge distillation is a training technique in which a **student model learns to reproduce useful behaviour from a teacher model**. The teacher is often larger, more capable or more expensive to run. The goal is to transfer selected capabilities into a model that is cheaper, faster or easier to deploy.

Distillation is sometimes described as model compression, but it does not simply shrink a model file. It trains another model to approximate some of the teacher's behaviour. The student normally has its own architecture and parameters.

## The basic idea

A teacher processes training examples and supplies a richer learning signal than a simple correct/incorrect label. A student is trained against that signal, often alongside the original labels or task objective.

![Knowledge distillation: a teacher model provides targets or examples that are used to train a smaller student model.](images/teacher-student.svg)

The teacher is generally used during training, not every time the student answers a user. Once training is complete, the student can run independently. This is what makes the method useful for deployment on less powerful hardware or at lower inference cost.

## How it works

### 1. Choose a teacher and a student

The teacher may be a large language model, an ensemble, or a specialist model. The student is selected for the intended deployment constraints: latency, memory, throughput, hardware, licence and operating cost.

The student does not have to be a smaller copy of the teacher. It can use a different model family or architecture, provided its training pipeline can turn the teacher's outputs into useful supervision.

### 2. Create training signals

There are several ways to transfer knowledge:

- **Logit or probability distillation:** the teacher returns scores or probability distributions over possible outputs. The student learns to match them. These are often called *soft targets* because they contain information about plausible alternatives, not only the top answer.
- **Response or sequence distillation:** the teacher generates answers, explanations, code or other sequences. Those outputs become examples for supervised fine-tuning of the student.
- **Reasoning-trace distillation:** where appropriate and permitted, the teacher generates worked solutions or intermediate reasoning traces. The student is trained on selected traces and final answers. This transfers demonstrated problem-solving patterns; it does not prove that the student uses the same internal process.
- **Feature or representation distillation:** when internal model states are available, the student is trained to align selected hidden representations, attention patterns or intermediate features with the teacher.
- **Preference and evaluation signals:** a teacher or evaluator can rank candidate responses, critique them or provide feedback used in preference optimisation and data filtering.

![Common knowledge-distillation signals: matching output distributions, learning from generated responses, or aligning internal representations.](images/distillation-signals.svg)

These approaches can be combined. In black-box distillation, the trainer can query the teacher but cannot inspect its internal weights or activations. White-box approaches have access to additional internal signals, such as logits or hidden states.

### 3. Train the student

For classical logit distillation, a temperature parameter is often used to soften the teacher's output distribution. A higher temperature makes lower-ranked alternatives more visible to the student. Training can combine a distillation loss with the ordinary task loss:

- **Distillation loss:** encourages the student's output distribution to resemble the teacher's.
- **Task loss:** encourages the student to match trusted labels or reference answers.

The balance between these objectives, the temperature, data quality and student capacity all affect the result. For language models, sequence-level training on teacher-generated examples is also common and does not require access to the teacher's logits.

### 4. Evaluate the result

A student should be compared with both its base model and its teacher on the same held-out evaluation set. Measure more than a single benchmark score:

- task accuracy and reasoning quality;
- factuality, calibration and robustness to unfamiliar inputs;
- safety, refusal behaviour and demographic or other relevant biases;
- latency, throughput, memory use and energy per request;
- performance at the actual context lengths and deployment hardware;
- licence, data provenance and privacy constraints.

A student can be much smaller and faster while losing capabilities that were not well represented in the distillation data. Benchmark gains on a narrow task do not establish that it is equivalent to the teacher in general.

## Example: DeepSeek-R1 distillation

A prominent LLM example is the DeepSeek-R1 release in January 2025. DeepSeek published six dense distilled checkpoints based on Qwen and Llama model families: 1.5B, 7B, 8B, 14B, 32B and 70B parameter variants. The project says these models were fine-tuned using approximately 800,000 samples curated with DeepSeek-R1.

This is primarily **response/sequence-level distillation followed by supervised fine-tuning**: the smaller base models learn from examples generated or curated using the larger reasoning model. It should not be confused with the classic approach of matching every teacher logit at every token.

DeepSeek reported, among other results, 55.5% on AIME 2024 for DeepSeek-R1-Distill-Qwen-7B and 72.6% on AIME 2024 for DeepSeek-R1-Distill-Qwen-32B. These are the project's reported benchmark results, not a guarantee of equivalent performance across all tasks or independent proof that the student matches the teacher. Benchmark versions, prompts, sampling settings and evaluation procedures matter when comparing models.

The example illustrates why distillation is useful: a smaller model can acquire strong task-specific reasoning behaviour from carefully selected teacher outputs without reproducing the teacher's full training run.

## What distillation can and cannot do

| Potential benefit | Important qualification |
| --- | --- |
| Lower inference cost and memory requirements | Training the student and generating teacher data can itself be expensive. |
| Lower latency or local deployment | Actual speed depends on architecture, quantisation, hardware and serving stack. |
| Transfer of specialised skills | The student may generalise poorly outside the training distribution. |
| Reuse of a strong teacher's outputs | Teacher errors, biases and unsafe behaviours can be copied. |
| Use a closed teacher to train an open student | Provider terms, copyright, privacy and model licences still apply. |
| Improve a small model on a narrow task | This does not necessarily improve broad capability or calibration. |

Distillation also creates a risk of **capability narrowing**: if the training set over-represents a small set of tasks, the student may become good at those tasks while forgetting or failing to learn other behaviours. Synthetic examples should be filtered, deduplicated and checked for factuality, diversity and safety.

## Distillation is not the same as quantisation or pruning

These techniques are often grouped under model efficiency, but they work differently:

- **Distillation** trains a student model to imitate a teacher using outputs, labels or internal signals.
- **Quantisation** stores and computes model weights or activations at lower numerical precision, reducing memory and often improving inference efficiency.
- **Pruning** removes selected weights, neurons, heads or other structures from a model, usually with additional fine-tuning to recover quality.

They can be combined: a distilled student can subsequently be quantised or pruned.

## When to use it

Distillation is attractive when a capable teacher is available and the deployment workload is understood. It is particularly useful for domain-specific assistants, classification, extraction, routing, code tasks and other workloads where a compact model can be evaluated against clear acceptance criteria.

It is less attractive when the target requires the teacher's broad, changing knowledge, when high-quality representative training data cannot be obtained, or when the cost of generating and validating teacher outputs outweighs the expected serving savings.

## Further reading

- Hinton, Vinyals and Dean, [*Distilling the Knowledge in a Neural Network* (2015)](https://arxiv.org/abs/1503.02531) — foundational treatment of soft targets and temperature-based distillation.
- DeepSeek-AI, [*DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning* (2025)](https://arxiv.org/abs/2501.12948) — describes the R1 training pipeline and the distilled Qwen/Llama models.
- [DeepSeek-R1 official repository](https://github.com/deepseek-ai/DeepSeek-R1) — model variants, usage notes and licence information.
- Wen, Shi and Mou, [*Knowledge Distillation for Language Models* (NAACL 2025 tutorial)](https://aclanthology.org/2025.naacl-tutorial.4/) — overview of methods and applications for language models.
- Fang et al., [*Knowledge Distillation and Dataset Distillation of Large Language Models* (2025)](https://arxiv.org/abs/2504.14772) — distinguishes model knowledge transfer from dataset compression.
