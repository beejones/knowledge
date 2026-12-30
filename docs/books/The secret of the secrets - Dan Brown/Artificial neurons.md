---
tags:
  - dan-brown
  - the-secret-of-secrets
  - artificial-neurons
  - neural-networks
  - computational-neuroscience
---

**Artificial neurons are electronic or bioelectronic devices designed to imitate the behaviour of biological neurons.** They can receive signals, process information, generate electrical impulses and communicate with other artificial or biological neurons.

![Simplified feed-forward artificial neural network with input, hidden and output layers.](images/artificial-neural-network.svg)

They are particularly interesting because they could eventually connect conventional computers directly with the human nervous system.

There are several different types, so let's distinguish them.

# 1. What is an artificial neuron?

First, consider a biological neuron.



A biological neuron has several important components:

- **Dendrites:** Receive signals from other neurons.
- **Cell body:** Integrates incoming information.
- **Axon:** Transmits electrical impulses.
- **Synapses:** Communicate with other neurons.

A neuron receives thousands of inputs. If the combined input reaches a certain threshold, it generates an electrical impulse called an action potential.

An artificial neuron attempts to reproduce some of this behaviour electronically.

For example:

```text
       INPUT SIGNALS
          ↓
    ┌─────────────┐
    │             │
    │  ARTIFICIAL │
    │   NEURON    │
    │             │
    └─────────────┘
          ↓
    Signal processing
          ↓
     Output impulse
          ↓
     Other neurons
```

The important difference is that an artificial neuron doesn't necessarily need to imitate the biological structure. It only needs to reproduce selected functions.

# 2. Three types of artificial neurons

This distinction is important because the term artificial neuron is used for several technologies.

## A. Software artificial neurons

These are the mathematical building blocks of artificial neural networks, including those used in ChatGPT.

They receive numerical inputs, multiply them by weights, combine the results and apply an activation function.

For example:

\[
y=f(w_1x_1+w_2x_2+b)
\]

Where:
- \(x\) = input values.
- \(w\) = connection weights.
- \(b\) = bias.
- \(f\) = activation function.
- \(y\) = output.

Millions or billions of these mathematical units can form an artificial neural network.

They don't physically resemble biological neurons.

## B. Electronic artificial neurons

These are physical electronic circuits that imitate biological neuronal behaviour.

They can reproduce:
- Electrical impulses.
- Firing thresholds.
- Refractory periods.
- Signal integration.
- Certain forms of adaptation.

Some use conventional silicon electronics. Others use memristors, organic semiconductors or electrochemical materials.

They are particularly interesting for neuromorphic computing.

## C. Biohybrid artificial neurons

This is probably the most fascinating category in relation to your interest in brain-computer interfaces.

These devices combine electronics with biological tissue.

For example:
- An electronic device detects electrical activity from living neurons.
- It processes the signal.
- It generates an output that stimulates another neuron.

The objective is to create a functional interface between biological and artificial neural networks.

Research into soft, biohybrid and living neural interfaces is progressing, although seamless integration remains a major challenge. [Nature](https://www.nature.com/articles/s41467-025-57016-0?utm_source=chatgpt.com)

# 3. What materials are used?

Researchers are experimenting with several materials.



| Material | Purpose |
|---|---|
| Silicon | Conventional electronic neural circuits |
| Memristors | Mimic synaptic behaviour and memory |
| Organic semiconductors | Flexible electronic neurons |
| Conducting polymers | Interface with biological ions |
| Graphene | Conductive and potentially flexible interfaces |
| Carbon nanotubes | Nanoscale electrical interfaces |
| Ionic materials | Reproduce aspects of biological electrochemical signalling |

An especially interesting technology is the **organic electrochemical transistor (OECT)**.

Unlike conventional silicon transistors, OECTs use the movement of ions within an organic semiconductor to control electrical conductivity.

This makes them particularly interesting for interfacing electronics with biological tissue.

Researchers published work on organic electrochemical neurons for neuromorphic perception in *Nature Electronics* in 2024. [Nature](https://www.nature.com/articles/s41928-024-01200-5?utm_source=chatgpt.com)

# 4. What are the applications?

There are several potentially transformative applications.

### A. Brain-computer interfaces

Imagine connecting an artificial neural network directly to your brain.

The system could:

1. Read electrical signals from your neurons.
2. Interpret your intended movements.
3. Translate those intentions into computer commands.
4. Return sensory information to your nervous system.

This is already possible in limited forms through experimental brain-computer interfaces.

Potential applications include controlling computers, robotic arms and communication systems for people with severe paralysis.

### B. Restoring damaged neural connections

Suppose a spinal cord injury interrupts communication between the brain and the legs.

An artificial neural interface could potentially bridge the damaged pathway.

```text
BRAIN
  |
  | Neural signals
  |
Artificial interface
  |
  | Processed signals
  |
Spinal cord / peripheral nerves
  |
  |
MUSCLES
```

Research into brain-spine interfaces has already demonstrated that electronic systems can help restore walking in selected people with spinal cord injuries.

This is not yet equivalent to replacing damaged neurons individually, but it demonstrates the potential of neural interfaces.

### C. Artificial sensory systems

Artificial neurons could help create electronic systems that imitate biological senses.

Examples include:

- Artificial vision.
- Electronic skin.
- Artificial hearing.
- Chemical sensing.
- Artificial touch.

For example, an electronic skin sensor could detect pressure and convert it into electrical impulses resembling those produced by biological sensory neurons.

This could provide sensory feedback to a robotic hand or prosthetic limb. [PubMed](https://pubmed.ncbi.nlm.nih.gov/39537845/?utm_source=chatgpt.com)

### D. Neuromorphic computing and AI

This is particularly interesting from a computing perspective.

Conventional computers separate processing and memory.

The brain does not operate in quite the same way.

Neural networks continuously modify the strength of their connections.

Artificial neurons and synapses can attempt to reproduce this behaviour.

The potential benefits include:

- Very low-power computing.
- Real-time sensory processing.
- Learning from temporal patterns.
- Autonomous robotics.
- More efficient edge AI.

This is an active research field, with experimental systems using artificial neurons and synapses. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42591065/?utm_source=chatgpt.com)

### E. Treating neurological disorders

Artificial neural devices could potentially help with:

- Parkinson's disease.
- Epilepsy.
- Spinal cord injuries.
- Sensory impairments.
- Certain forms of paralysis.

Deep brain stimulation is already an established treatment for selected neurological conditions. Future artificial neural systems could provide more adaptive, closed-loop stimulation.

# 5. Artificial neurons and consciousness

Now we arrive at the most interesting question.

Suppose we eventually create an artificial neuron that behaves almost identically to a biological neuron.

Then connect billions of these artificial neurons into a network.

Could that network become conscious?

There are several competing perspectives:

| Theory | Position |
|---|---|
| Functionalism | A sufficiently similar information-processing system could potentially be conscious. |
| Biological naturalism | Consciousness may depend on specific biological properties of living brains. |
| Integrated Information Theory | Consciousness depends on the integrated causal structure of a system. |
| Orch-OR | Consciousness involves proposed quantum processes in biological microtubules. |
| Panpsychism | Consciousness may be a fundamental feature of reality. |

We don't currently know which, if any, is correct.

Importantly, reproducing neuronal electrical activity does not demonstrate that a device has subjective experience.

An artificial neuron can imitate a biological neuron's behaviour without necessarily experiencing anything.

# 6. How close are we?

Here is a realistic assessment:

| Technology | Development status |
|---|---|
| Mathematical artificial neurons | Mature; used extensively in AI |
| Silicon artificial neurons | Demonstrated experimentally |
| Memristive artificial synapses | Experimental, with increasingly sophisticated prototypes |
| Organic electrochemical neurons | Active research |
| Artificial sensory neurons | Experimental prototypes |
| Electronic-biological neural interfaces | Demonstrated, with clinical applications in related technologies |
| Artificial neural networks integrated with living neurons | Early research |
| Complete artificial replacement of a biological neural network | Not currently achievable |
| Artificial consciousness | Unknown; no demonstrated example |

A useful recent overview is the 2026 review *Neuromorphic Devices and Computing for Sensing, Memory, and Control*. It examines artificial neurons, synapses, sensory systems and biohybrid computing. [PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13470304/?utm_source=chatgpt.com)

---

# 7. The connection with the nanoelectric biofilament in Dan Brown's book

Let's bring this back to *The Secret of Secrets*.

Imagine the following technological architecture:

1. **Nanoelectric biofilaments** establish extremely fine electrical interfaces with biological neurons.
2. **Artificial neurons** process and transmit neural signals.
3. **Artificial synapses** reproduce aspects of neural plasticity.
4. **Neuromorphic networks** connect thousands or millions of artificial neurons.
5. **Brain-computer interfaces** provide communication between the biological brain and external computing systems.

This is a plausible direction for future neurotechnology, although the complete architecture described in the novel does not exist.

The distinction I find particularly fascinating is that we are gradually learning to reproduce some of the brain's physical information-processing mechanisms without understanding exactly how subjective consciousness emerges.

**We may eventually become very good at building artificial systems that behave like brains before we understand why biological brains produce conscious experience.**

That is one of the biggest unanswered questions in neuroscience and artificial intelligence.