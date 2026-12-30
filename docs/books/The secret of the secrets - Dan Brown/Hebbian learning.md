---
tags:
  - dan-brown
  - the-secret-of-secrets
  - hebbian-learning
  - synaptic-plasticity
  - neuroscience
  - learning
---

**Hebbian learning** is one of the fundamental principles explaining how the brain learns and forms memories by strengthening connections between neurons.

It is often summarised by the famous phrase:

> **"Neurons that fire together, wire together."**

The principle was proposed by Canadian psychologist Donald Hebb in his 1949 book *The Organization of Behavior*.

## 1. How does it work?



Imagine two neurons:

- Neuron A receives information.
- Neuron B receives information from neuron A.

When neuron A repeatedly contributes to activating neuron B, the connection between them can become stronger.

Over time, neuron B becomes more likely to respond when neuron A is active.

This is called **synaptic plasticity**.

For example:

1. You repeatedly see a red apple.
2. Your brain activates networks representing its colour, shape and characteristics.
3. Connections between neurons involved in these representations can strengthen.
4. Later, seeing a red apple activates a familiar network more efficiently.

This is one mechanism through which learning changes the brain.

## 2. What happens inside the synapse?

A synapse is the connection between two neurons.

When a neuron sends a signal, it releases neurotransmitters into the synaptic gap.

Repeated, appropriately timed activity can produce changes such as:

- Increased sensitivity of the receiving neuron.
- Changes in the number or activity of receptors.
- Increased neurotransmitter release.
- Structural changes to synaptic connections.

One important mechanism is called **Long-Term Potentiation (LTP)**.

LTP is a persistent strengthening of communication between neurons following particular patterns of activity.

It is particularly well studied in the hippocampus, a brain region important for forming new memories.

## 3. Hebbian learning in everyday life

Consider learning to play table tennis.

Initially:
- Your brain has relatively weak neural pathways for a particular stroke.
- Your movements are inconsistent.
- You need conscious attention to execute the technique.

With repetition:
- Neurons involved in visual processing, movement planning and muscle coordination repeatedly activate together.
- Relevant connections become more efficient.
- The movement becomes increasingly automatic.

This is one reason practice makes skills more reliable.

The same principle applies to:
- Learning languages.
- Memorising information.
- Recognising faces.
- Developing habits.
- Learning musical instruments.

## 4. Can Hebbian learning also create bad habits?

Absolutely.

The brain does not distinguish between connections that are beneficial and those that are harmful.

Repeated activation can strengthen both.

For example:

- Repeated anxiety can reinforce neural pathways associated with fear.
- Repeated negative thinking can make certain thought patterns easier to reactivate.
- Addictive behaviours can strengthen reward-related neural circuits.

This is one reason changing habits can be difficult: established neural pathways can become increasingly efficient.

However, the brain remains plastic. New learning and experiences can modify these pathways.

## 5. Hebbian learning and artificial intelligence

This is where it connects to our earlier discussion about artificial neurons.

Hebbian learning is also used in artificial neural networks.

A simplified mathematical version is:

\[
\Delta w_{ij} = \eta x_i y_j
\]

Where:

- \(w_{ij}\) = connection strength between two artificial neurons.
- \(\eta\) = learning rate.
- \(x_i\) = activity of the sending neuron.
- \(y_j\) = activity of the receiving neuron.

If both neurons are active, the connection becomes stronger.

This is a local learning rule: the connection can be adjusted using information available at the connection itself.

Modern AI systems often use more sophisticated learning algorithms, such as backpropagation, rather than simple Hebbian learning.

## 6. The connection with consciousness and memory

This is particularly interesting in the context of *The Secret of Secrets*.

Hebbian learning provides a possible explanation for how experiences become physically embedded in the brain.

Think about remembering a childhood holiday.

The memory is not necessarily stored in one individual neuron. Instead, it involves distributed patterns of connections across neural networks.

When you remember the holiday, parts of that network become active again, reconstructing aspects of the original experience.

This is called **memory reactivation or retrieval**.

It supports the idea that memories are physically represented through changes in neural connections.

However, there is an important distinction:

Hebbian learning helps explain how the brain changes through experience. It does not explain completely why those changes produce subjective experiences — why remembering a holiday feels like something rather than simply activating neurons.

That remains part of the deeper problem of consciousness.

---

### One final interesting concept: STDP

A refinement of Hebbian learning is called **Spike-Timing-Dependent Plasticity (STDP)**.

It considers not only whether two neurons fire together, but also *which neuron fires first*.

- If neuron A fires shortly before neuron B, their connection may strengthen.
- If neuron B fires before neuron A, their connection may weaken.

This allows the brain to learn relationships between events over time.

It is an important mechanism investigated in neuroscience and neuromorphic computing.

**The big takeaway:** Hebbian learning explains how repeated experiences can physically reshape the brain. Your memories, skills and habits are not simply information stored somewhere; they are associated with changing patterns of connectivity throughout your nervous system.