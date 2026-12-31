---
title: "Sobol sequences: quasi-Monte Carlo sampling and optimization"
description: "How Sobol low-discrepancy sequences create space-filling sample designs, how they are used in optimization, and how they differ from TPE."
tags:
  - sobol-sequences
  - quasi-monte-carlo
  - low-discrepancy-sampling
  - hyperparameter-optimization
  - sensitivity-analysis
  - statistics
  - optuna
---

# Sobol sequences: quasi-Monte Carlo sampling and optimization

A **Sobol' sequence** is a deterministic, low-discrepancy sequence used to spread sample points evenly through a multidimensional space. It is a form of **quasi-Monte Carlo (QMC)** sampling. Unlike ordinary pseudo-random sampling, which can create clusters and gaps by chance, a Sobol design aims to cover the search space more uniformly with a limited number of points.

This makes Sobol sequences useful for numerical integration, uncertainty quantification, simulation experiments and the initial exploration of machine-learning hyperparameters. They are also available as an optimization sampler in libraries such as Optuna.

![Illustrative comparison of a 64-point pseudo-random design and a 64-point scrambled Sobol design in two dimensions.](images/sobol-point-coverage.svg)

## 1. The basic idea

Suppose an experiment has three parameters: learning rate, batch size and weight decay. Each parameter is scaled to the unit interval, so a candidate configuration is a point in the cube `[0, 1)^3`.

A Sobol sequence generates points in that unit cube with a **low-discrepancy** property: across many axis-aligned regions, the fraction of points in a region tends to track the region's volume more closely than a typical pseudo-random sample of the same size. This is a space-filling property, not a guarantee that every objective function will be optimized well.

The sequence is constructed using digital arithmetic and direction numbers. In practical use, you normally ask a library to generate the points rather than implement the sequence yourself.

### Why powers of two matter

Sobol sequences have especially useful balance properties when the number of points is `N = 2^m` (for example 32, 64, 128 or 256). SciPy provides `random_base2(m)` for this purpose. Taking an arbitrary number of points, skipping the initial point, or thinning the sequence can compromise the balance properties. Scrambling can randomize the design while retaining important QMC properties and can support replicate-based uncertainty assessment.

## 2. Generate a Sobol design with SciPy

```python
import numpy as np
from scipy.stats import qmc

# Three dimensions: learning rate, batch size, and weight decay.
sampler = qmc.Sobol(d=3, scramble=True, seed=42)
unit_cube = sampler.random_base2(m=7)  # 2**7 = 128 points

# Map each dimension from [0, 1) to the desired parameter bounds.
lower = [1e-5, 16, 1e-7]
upper = [1e-1, 256, 1e-2]
configurations = qmc.scale(unit_cube, lower, upper)

print(configurations.shape)  # (128, 3)
```

For parameters spanning several orders of magnitude, sample in log space: transform the unit-cube coordinate to the logarithm of the bounds, then exponentiate. Integer and categorical parameters need an explicit mapping from the unit interval to valid choices; be aware that such transformations can affect the balance properties of the resulting discrete design.

## 3. Using Sobol sampling for hyperparameter optimization

A Sobol sampler can propose a broad, structured set of configurations. You evaluate each configuration with the expensive objective function—for example, train a neural network and record its validation loss. The key distinction is that the next Sobol point comes from the sequence, not from a model of which earlier trials performed best.

Optuna exposes this through `QMCSampler` with `qmc_type="sobol"`:

```python
import optuna


def objective(trial):
    learning_rate = trial.suggest_float(
        "learning_rate", 1e-5, 1e-1, log=True
    )
    batch_size = trial.suggest_int("batch_size", 16, 256, log=True)
    weight_decay = trial.suggest_float(
        "weight_decay", 1e-7, 1e-2, log=True
    )

    return train_and_measure_validation_loss(
        learning_rate, batch_size, weight_decay
    )


sampler = optuna.samplers.QMCSampler(
    qmc_type="sobol",
    scramble=True,
    seed=42,
)
study = optuna.create_study(direction="minimize", sampler=sampler)
study.optimize(objective, n_trials=128)
```

`train_and_measure_validation_loss` is a placeholder for your model-training and evaluation code. The example uses 128 trials, a power of two. Optuna's QMC sampler requires SciPy. Its relative search space is inferred from the first trial and cannot be changed afterwards; parameters outside that relative space may be handled by the independent sampler. This makes a stable, fixed-dimensional search space a good fit. Check the documentation for the exact behaviour of the Optuna version you use.

## 4. Sobol sampling versus TPE

Sobol and TPE can both be used to explore expensive hyperparameter spaces, but they make decisions in fundamentally different ways.

![Conceptual comparison of Sobol's sequence-driven sampling and TPE's feedback-driven proposal loop.](images/sobol-versus-tpe.svg)

| Aspect | Sobol QMC sampler | TPE sampler |
|---|---|---|
| Main principle | Low-discrepancy, space-filling sequence | Sequential model-based optimization |
| Uses previous objective scores to choose the next point? | No; the sequence itself determines the next point | Yes; it models parameter values associated with better and remaining trials |
| Main strength | Broad, even initial coverage of a fixed search space | Adaptive focus on promising regions of the search space |
| Search-space fit | Best with a stable, fixed-dimensional numerical space; mixed/discrete variables need mappings or fallback handling | Handles numerical, categorical and conditional/tree-structured spaces naturally |
| Reproducibility | Deterministic if unscrambled; scrambled designs can be reproducible with a fixed seed | Reproducible when configured with a fixed seed, subject to execution and parallelism details |
| Typical role | Design of experiments, global exploration, integration and uncertainty work | Exploitation guided by observed trial performance |

### When should you choose each one?

**Choose Sobol sampling when** you want a well-spread initial design, have a fixed numerical search space, need a reproducible experiment plan, or want to estimate an integral or explore model behaviour across its input range.

**Choose TPE when** evaluations are expensive and you want later trials to learn from earlier scores, especially when the space contains categorical or conditional choices. TPE models a density for better-performing configurations and another for the rest, then prefers candidates with a high `l(x) / g(x)` ratio. See [Bayesian optimization with TPE](../bayesian-tpe/index.md).

**Use them together as stages when useful:** a Sobol design can provide broad initial observations; an adaptive optimizer such as TPE can then use those observations to concentrate later evaluations. This is a workflow choice, not a property of the Sobol sequence itself. The mechanics of transferring trials depend on the optimization library.

Neither method is universally better. Compare them on the same objective, budget, search space and evaluation conditions, and repeat stochastic experiments with multiple seeds.

## 5. Sobol sequences are not the same as Sobol sensitivity analysis

The name “Sobol” is also used for **variance-based global sensitivity analysis**, commonly called Sobol sensitivity analysis. This is related to the same numerical-analysis tradition, but it answers a different question.

- **Sobol sequence sampling:** Where should we place input points to cover a multidimensional domain efficiently?
- **Sobol sensitivity analysis:** How much of the variance in a model's output is attributable to each uncertain input, including interactions?

Sensitivity analysis reports indices such as:

- `S1` (first order): the share of output variance attributable to one input on its own.
- `S2` (second order): the contribution from interaction between a pair of inputs.
- `ST` (total order): the input's total contribution, including interactions with other inputs.

A Sobol or Saltelli-style structured sample design is commonly used to estimate these indices. Tools such as SALib separate the sampling, model evaluation and analysis steps. A high `ST` relative to `S1` can indicate that a parameter participates in important interactions. These indices describe model sensitivity; they do not directly identify the parameter values that minimize a loss function.

![Illustrative first-order and total-order Sobol sensitivity indices, with the difference showing interaction effects.](images/sobol-sensitivity-indices.svg)

## 6. Applications

| Application | How Sobol methods help |
|---|---|
| Hyperparameter search | Provide broad coverage of a fixed numerical tuning space. |
| Numerical integration | Estimate multidimensional integrals and expectations with low-discrepancy points. |
| Uncertainty quantification | Propagate uncertain input distributions through simulations. |
| Global sensitivity analysis | Identify influential parameters and interactions using variance-based indices. |
| Engineering simulation | Explore design tolerances and operating envelopes with a limited simulation budget. |
| Scientific modelling | Build structured experimental designs before expensive model evaluations. |

## 7. Limitations and practical cautions

- Low discrepancy is not a promise of a better optimum for every objective. Performance depends on dimension, effective dimension, smoothness, parameter transformations and the shape of the good region.
- A Sobol design is not inherently adaptive: poor early evaluations do not cause the next sequence point to move toward a better region.
- Standard balance recommendations rely on using complete power-of-two blocks. Avoid arbitrary thinning or dropping points when you need the formal balance properties.
- Scrambling adds randomization; record the seed and use independent scrambled replicates when you need a measure of sampling variability.
- Discrete, categorical and conditional spaces require careful mappings. The mapping and sampler implementation determine whether the QMC structure is retained.
- In distributed Optuna studies, the QMC samplers should share the same scrambling seed as documented; asynchronous workers can otherwise degrade the low-discrepancy design.
- Sobol sensitivity indices require a designed set of model evaluations and can be costly when the model has many inputs or second-order effects are requested.

## Further reading

- Sobol' (1967), *The distribution of points in a cube and the accurate evaluation of integrals* — the foundational paper on Sobol sequences. The reference is listed in the [SciPy Sobol documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.qmc.Sobol.html).
- [SciPy: `scipy.stats.qmc.Sobol`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.qmc.Sobol.html) — sequence generation, scrambling, power-of-two sample sizes and examples.
- [Optuna: QMCSampler](https://optuna.readthedocs.io/en/stable/reference/samplers/generated/optuna.samplers.QMCSampler.html) — Sobol-based QMC sampling for hyperparameter optimization.
- [Optuna: TPESampler](https://optuna.readthedocs.io/en/stable/reference/samplers/generated/optuna.samplers.TPESampler.html) — the adaptive TPE alternative.
- [SALib: sensitivity-analysis basics](https://salib.readthedocs.io/en/stable/user_guide/basics.html) — first-, second- and total-order Sobol sensitivity indices.
- [Sobol' sensitivity analysis](https://doi.org/10.1016/S0378-4754(00)00270-6) — foundational variance-based sensitivity-analysis reference (Saltelli et al.).

---

*Terminology note: this article focuses on Sobol' low-discrepancy sequences as a sampling method and explains Sobol sensitivity analysis separately to avoid confusing the two uses of the name.*
