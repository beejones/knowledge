---
tags:
  - dan-brown
  - the-secret-of-secrets
  - menger-sponge
  - fractals
  - geometry
  - mathematics
---

The **Menger sponge** is a fascinating three-dimensional fractal. You can think of it as the three-dimensional equivalent of the Koch snowflake.

It is created by repeatedly removing smaller cubes from a larger cube, following a very simple mathematical rule.

The result is a structure with an extraordinary property: **it has zero volume but an infinitely large surface area**.

![Conceptual construction of a Menger sponge by repeated removal of central subcubes.](images/menger-sponge-construction.svg)

Let's build it step by step.

## 1. Start with an ordinary cube



Start with a solid cube.

Imagine that each side is divided into three equal sections, creating:

\[
3 \times 3 \times 3 = 27
\]

smaller cubes.

## 2. Remove 7 cubes

Now remove:
- The cube in the centre.
- The six cubes in the centre of each face.

You remove 7 cubes and retain 20.

You now have the first iteration of the Menger sponge.

## 3. Repeat the process

Apply exactly the same procedure to each of the remaining 20 cubes.

Each cube is divided into 27 smaller cubes, and 7 are removed.

You now have:

\[
20 \times 20 = 400
\]

remaining cubes.

Repeat again:

\[
20^3 = 8,000
\]

And again:

\[
20^4 = 160,000
\]

The structure becomes increasingly intricate, with holes inside holes inside holes.

## 4. The extraordinary mathematics

Three properties make the Menger sponge particularly interesting.

### A. Its volume approaches zero

At every iteration, only 20 out of 27 smaller cubes remain.

Therefore, the volume is multiplied by:

\[
\frac{20}{27}
\]

at every iteration.

After \(n\) iterations:

\[
V_n = V_0\left(\frac{20}{27}\right)^n
\]

As the number of iterations approaches infinity:

\[
\boxed{V \rightarrow 0}
\]

The sponge has no volume in the mathematical limit!

### B. Its surface area approaches infinity

Every iteration creates additional exposed surfaces inside the structure.

The surface area is multiplied by:

\[
\frac{20}{9}
\]

at each iteration.

Consequently:

\[
A_n = A_0\left(\frac{20}{9}\right)^n
\]

Since \(20/9 > 1\):

\[
\boxed{A \rightarrow \infty}
\]

So we have a structure with zero volume but infinite surface area.

### C. Its fractal dimension

The fractal dimension is:

\[
D = \frac{\log(20)}{\log(3)}
\]

\[
\boxed{D \approx 2.7268}
\]

This is particularly interesting.

- A flat surface has dimension 2.
- A solid cube has dimension 3.
- The Menger sponge has a dimension between 2 and 3.

It is more complex than a surface but never becomes a conventional solid volume.

## 5. Why is it called a sponge?

Because it resembles a highly porous three-dimensional structure.

It contains holes at every scale. If you zoom into it, you find smaller versions of the same structure.

Unlike an ordinary sponge, however, the mathematical Menger sponge has an infinite hierarchy of holes.



## 6. Where does this become interesting scientifically?

The Menger sponge illustrates principles that appear in several scientific fields.

| Field | Connection |
|---|---|
| Materials science | Porous materials and complex internal surfaces |
| Chemistry | Surface-area effects in porous structures |
| Biology | Complex branching and porous biological structures |
| Physics | Fractal geometries in certain physical systems |
| Mathematics | Topology, geometry and dimensionality |
| Computer graphics | Recursive 3D modelling |

Real porous materials do not have infinitely many scales or exactly zero volume. The Menger sponge is an ideal mathematical construction.

## 7. The connection with consciousness

This is where I think the Menger sponge becomes an interesting conceptual model.

Consider the following analogy:

A conventional cube is a relatively simple structure. The Menger sponge starts with that cube and repeatedly introduces complexity through a simple recursive rule.

Similarly, the brain is organised at multiple scales:

1. Individual neurons.
2. Neural connections.
3. Local neural networks.
4. Larger brain regions.
5. Networks connecting distant brain regions.

Some researchers investigate whether the brain's organisation and activity have fractal properties across these different scales.

One possible implication is that multiscale organisation could help the brain integrate information efficiently.

However, we should not confuse the mathematical analogy with a scientific explanation: **there is no evidence that consciousness is a Menger-sponge-like structure or that fractal geometry proves consciousness exists outside the brain.**

---

### One fascinating comparison

| Fractal | Dimension | Interesting property |
|---|---:|---|
| Koch snowflake boundary | 1.262 | Infinite perimeter, finite enclosed area |
| Menger sponge | 2.727 | Infinite surface area, zero volume |
| Ordinary cube | 3 | Finite volume and surface area |

The Koch snowflake and Menger sponge demonstrate something remarkable: mathematical objects can have properties that seem impossible from the perspective of ordinary geometry.

And that is precisely why fractal geometry is so useful when studying complex systems.