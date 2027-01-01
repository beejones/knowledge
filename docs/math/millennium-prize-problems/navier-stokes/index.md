---
tags:
  - mathematics
  - millennium-prize-problems
  - fluid-dynamics
  - partial-differential-equations
---

# Navier–Stokes Existence and Smoothness

The **Navier–Stokes existence and smoothness problem** is one of the seven Millennium Prize Problems announced by the Clay Mathematics Institute in 2000. It asks a deceptively simple question: when a three-dimensional fluid starts moving smoothly, do the equations that describe it guarantee that its motion remains mathematically smooth forever?

The equations are used to model fluids such as water and air. They are central to fluid mechanics, with applications ranging from aerodynamics and weather modelling to understanding blood flow.

## 1. What do the equations describe?

The Navier–Stokes equations express conservation of momentum for a moving fluid. In the standard incompressible, constant-density setting, they can be written as:

\[
\frac{\partial \mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\mathbf{u}
= -\frac{1}{\rho}\nabla p + \nu\Delta\mathbf{u} + \mathbf{f}
\]

with the incompressibility condition:

\[
\nabla\cdot\mathbf{u}=0.
\]

Here:

- \(\mathbf{u}\) is the fluid velocity field.
- \(t\) is time and \(\mathbf{x}\) is position.
- \(p\) is pressure and \(\rho\) is the constant density.
- \(\nu\) is the kinematic viscosity, which describes how strongly viscosity smooths velocity differences.
- \(\mathbf{f}\) represents external forces per unit mass.
- \(\nabla\cdot\mathbf{u}=0\) expresses incompressibility: fluid volume is locally preserved.

The nonlinear term \((\mathbf{u}\cdot\nabla)\mathbf{u}\) is especially important. It describes how the flow transports and changes its own momentum, and it makes the equations difficult to analyse.

## 2. What is the mathematical problem?

For three-dimensional space, start with a sufficiently smooth initial velocity field that has no sources or sinks of fluid. The challenge is to prove one of the following broad alternatives:

1. **Global existence and smoothness:** a smooth solution exists for all future time.
2. **Finite-time breakdown:** there is an admissible initial condition and forcing for which no globally smooth solution exists because a singularity develops in finite time.

A singularity in this setting means that a quantity controlling the fluid's motion becomes unbounded, or the solution otherwise loses the required smoothness, in finite time. It is not simply a visible whirlpool or ordinary turbulence. Turbulent flows can be complicated while the mathematical velocity field remains smooth.

The Clay problem is formulated precisely in terms of four alternatives: global smooth solutions or breakdown, considered both in all of \(\mathbb{R}^3\) and in a periodic domain. A proof of any one of the four statements would resolve the stated problem.

## 3. Why is three dimensions so difficult?

Viscosity tends to dissipate energy and smooth the flow. The nonlinear transport term can, however, move energy between different spatial scales. In three dimensions, the interaction between these effects is not yet controlled by the general estimates mathematicians have been able to prove for all admissible smooth initial data.

There are important partial results:

- Global smooth solutions are known for the corresponding two-dimensional problem.
- In three dimensions, global weak solutions are known to exist, but the general theory does not establish that they are always smooth or unique.
- For three-dimensional smooth solutions, mathematicians can prove regularity under additional conditions, but the Millennium problem asks for a result that covers the full class specified by the official formulation.

This is why numerical simulations and practical success in computational fluid dynamics do not settle the problem: they examine particular flows and finite computations, not every admissible initial condition for all time.

## 4. Status and recent developments

On 11 September 2026, the Clay Mathematics Institute published an announcement saying that the Navier–Stokes problem had *apparently* been settled, while noting that the work would be examined under the Institute's prize-evaluation process. The announcement itself is deliberately cautious; a public announcement or a computer-checked formalization should not be confused with the Institute's formal award decision.

OpenAI also published a proposed solution in September 2026, claiming a finite-time singularity and providing a Lean formalization. Its approach addresses the breakdown alternative in the Clay formulation. These are significant developments, but the mathematical claims, assumptions, formalization, and their relationship to the exact official problem statement need to be assessed carefully by the research community and the Clay Mathematics Institute.

For background on the proof assistant used in that formalization, see [Lean: Formalizing Mathematics](../../formalization/lean/index.md).

For the latest authoritative status, consult the [Clay Mathematics Institute's Navier–Stokes page](https://www.claymath.org/millennium/Navier-Stokes-Equation/) and its [11 September 2026 announcement](https://www.claymath.org/news/navier-stokes-announcement/). The [OpenAI research paper and Lean proof](https://openai.com/index/navier-stokes-solution/) describe OpenAI's claimed result.

## 5. Why does it matter?

A resolution would do more than answer a technical question about one system of equations. It would clarify the mathematical foundations of fluid mechanics and show whether the standard continuum model can, under the stated assumptions, develop a finite-time breakdown from smooth data.

It would also sharpen our understanding of the relationship between nonlinear dynamics, energy transfer, viscosity, and the formation of very small-scale structures in a fluid.

## Further reading

- [Clay Mathematics Institute: Navier–Stokes Equation](https://www.claymath.org/millennium/Navier-Stokes-Equation/)
- [Official problem description by Charles L. Fefferman (PDF)](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf)
- [Clay Mathematics Institute: Navier–Stokes announcement, 11 September 2026](https://www.claymath.org/news/navier-stokes-announcement/)
- [OpenAI: On the Navier–Stokes Millennium Prize Problem](https://openai.com/index/navier-stokes-solution/)
