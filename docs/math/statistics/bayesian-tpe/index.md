---
title: "Bayesian optimization with TPE"
description: "How the Tree-structured Parzen Estimator uses probabilistic density models to guide expensive search and hyperparameter tuning."
tags:
  - bayesian-optimization
  - tree-structured-parzen-estimator
  - tpe
  - hyperparameter-optimization
  - statistics
  - machine-learning
  - optuna
---

# Bayesian optimization with the Tree-structured Parzen Estimator (TPE)

The **Tree-structured Parzen Estimator (TPE)** is a Bayesian optimization method for choosing promising experiments when evaluating a candidate is expensive. It is widely used for hyperparameter tuning, AutoML and other configuration-search problems.

Instead of trying every possible configuration, TPE learns from previous trials. It models which parameter values tend to occur in better-performing trials and which tend to occur in the rest. It then proposes new candidates that look more promising according to those learned distributions.

![The TPE sequential optimization loop, from completed trials to a new candidate experiment.](images/tpe-optimization-loop.svg)

## 1. Why Bayesian optimization?

Many real optimization problems have a black-box objective function. You can choose a configuration, run an experiment and observe a score, but you cannot cheaply calculate the score for every possible configuration.

For machine learning, a single evaluation may require training a model and measuring its validation loss. A search can involve learning rate, batch size, optimizer, network depth, regularization, data augmentation and choices that are only relevant for particular model families.

Bayesian optimization is a **sequential model-based optimization** strategy:

1. Evaluate an initial set of configurations.
2. Fit a probabilistic model to the observations.
3. Use an acquisition rule to select a promising next configuration.
4. Run the expensive experiment and record its result.
5. Update the model and repeat.

The objective is to spend the evaluation budget more intelligently than blind enumeration or random search. It does not guarantee that the global optimum will be found.

## 2. What makes TPE different?

A common Gaussian-process approach models the distribution of outcomes given a configuration, written as `p(y | x)`. TPE takes a different route: it models parameter configurations given an outcome, `p(x | y)`, together with the distribution of outcomes.

For a minimization problem, TPE chooses a loss threshold `y*` that separates the better trials from the rest. The threshold is normally a quantile of the observed losses. If `gamma` is the fraction assigned to the better group, the two density models are:

- `l(x) = p(x | y < y*)`: the density of configurations associated with the better outcomes.
- `g(x) = p(x | y >= y*)`: the density of configurations associated with the remaining outcomes.

The symbols are often read as “ell” and “gee”. TPE fits these densities with Parzen estimators. For continuous variables, these are typically mixtures of kernels centred around observed values; categorical variables use probability distributions over choices. The original paper describes variants for uniform, log-uniform and categorical parameters.

![Conceptual example of the good-trial density l(x) and remaining-trial density g(x).](images/tpe-good-bad-densities.svg)

The algorithm draws candidate configurations from `l(x)` and favours candidates for which `l(x) / g(x)` is large. In plain language: prefer values that are common among good trials and comparatively uncommon among the rest.

For the standard minimization formulation, expected improvement can be expressed, up to a factor independent of `x`, as:

```text
EI(x) ∝ 1 / (gamma + (1 - gamma) * g(x) / l(x))
```

This explains why ranking candidates by the density ratio `l(x) / g(x)` is useful. The threshold and the fraction of trials assigned to the good group influence the exploration–exploitation balance.

## 3. Why is it called tree-structured?

The name refers to the **configuration space**, not to a decision-tree classifier. In many search problems, some parameters only exist after an earlier choice has been made.

For example, an experiment might first choose a model family:

- A transformer has attention heads, embedding size and transformer depth.
- A convolutional network has kernel sizes, channels and pooling choices.
- A support-vector machine has a kernel choice and kernel-specific parameters.

It would be wasteful or meaningless to assign every possible parameter to every model. A tree-structured search space represents these conditional branches and only activates parameters that belong to the selected branch.

![Example of a conditional, tree-structured hyperparameter search space.](images/tpe-conditional-search-tree.svg)

This structure makes TPE useful for mixed search spaces containing categorical, integer, continuous and conditional parameters. Implementations differ in how they model dependencies between parameters. Traditional independent TPE can miss interactions; multivariate and grouped variants are designed to model some of those relationships more directly.

## 4. The TPE loop step by step

1. **Start with observations.** An implementation often uses random sampling for an initial number of trials so it has data from which to estimate densities.
2. **Rank the completed trials.** Choose a loss quantile `y*`; trials below the threshold form the better set.
3. **Fit two estimators.** Build `l(x)` from the better set and `g(x)` from the remaining set, respecting the parameter types and conditional structure.
4. **Generate candidates.** Sample a collection of candidates from `l(x)`.
5. **Score candidates.** Evaluate the density ratio `l(x) / g(x)` (equivalently, the corresponding expected-improvement ranking in the standard formulation).
6. **Run the best candidate.** Evaluate the selected configuration using the real, expensive objective function.
7. **Update and repeat.** Add the observation and refit the estimators for the next trial.

## 5. Example: tuning a machine-learning model with Optuna

Optuna provides a `TPESampler`. The following example illustrates a conditional search: the optimizer chooses a model family, then only asks for parameters that apply to that family.

```python
import optuna


def objective(trial):
    model_family = trial.suggest_categorical(
        "model_family", ["mlp", "svm"]
    )

    if model_family == "mlp":
        learning_rate = trial.suggest_float(
            "learning_rate", 1e-5, 1e-1, log=True
        )
        layers = trial.suggest_int("layers", 1, 5)
        dropout = trial.suggest_float("dropout", 0.0, 0.6)
        return train_mlp_and_return_validation_loss(
            learning_rate, layers, dropout
        )

    kernel = trial.suggest_categorical(
        "kernel", ["linear", "rbf"]
    )
    if kernel == "rbf":
        c_value = trial.suggest_float("C", 1e-3, 1e3, log=True)
        gamma = trial.suggest_float("gamma", 1e-5, 1e1, log=True)
        return train_rbf_svm_and_return_validation_loss(c_value, gamma)

    c_value = trial.suggest_float("C", 1e-3, 1e3, log=True)
    return train_linear_svm_and_return_validation_loss(c_value)


sampler = optuna.samplers.TPESampler(seed=42)
study = optuna.create_study(direction="minimize", sampler=sampler)
study.optimize(objective, n_trials=100)

print(study.best_params)
print(study.best_value)
```

The three `train_*` functions are placeholders for the user's actual model-training and validation code. The key point is that the search space is conditional, and Optuna records the configuration and observed objective value for each trial.

## 6. Applications

| Application | What TPE can tune |
|---|---|
| Machine-learning hyperparameters | Learning rate, regularization, batch size, tree depth and optimizer choice. |
| Neural architecture search | Layer counts, widths, operations and architecture-specific options. |
| AutoML pipelines | Which preprocessing, feature-selection and estimator stages to include. |
| Robotics and control | Controller gains, policy parameters and simulation settings. |
| Scientific experiments | Protocol settings when each run is costly and parameter choices are mixed or conditional. |
| Software and systems tuning | Runtime, database, compiler or workload configuration parameters. |

TPE is especially attractive when evaluations are costly, the search space mixes categories and numerical parameters, and the space contains conditional branches. It is also used as one component in methods such as BOHB, which combines model-based proposals with multi-fidelity resource allocation.

## 7. Strengths and limitations

### Strengths

- Handles continuous, integer and categorical parameters.
- Naturally represents conditional and hierarchical search spaces.
- Does not require gradients of the objective function.
- Can guide search when only a limited number of expensive trials are affordable.
- Has practical implementations in widely used optimization libraries.

### Limitations

- It is not guaranteed to find a global optimum; outcomes depend on the search space, trial budget, noise and sampler settings.
- Early trials can be uninformative. Startup random sampling is commonly used before density estimates guide proposals.
- Independent parameter models can overlook interactions between variables. Multivariate or grouped variants can help, but are not a universal cure.
- A poor objective, leakage in validation, or an overfit validation set can lead the optimizer to select a misleading configuration.
- For some smooth, low-dimensional problems, Gaussian-process Bayesian optimization or other optimizers may be more suitable. Benchmark the method on the actual task.

TPE is therefore an optimization tool, not a substitute for good experiment design. Keep a final test set separate from the validation objective, record seeds and budgets, and compare against a sensible baseline such as random search.

## 8. Sobol sampling and TPE: complementary approaches

[Sobol sequences](../sobol/index.md) are low-discrepancy quasi-random designs that spread a fixed number of candidate points across a numerical search space. Unlike TPE, a standard Sobol sampler does not use previous objective scores to decide where the next point should go. TPE is adaptive: it updates its good-trial and remaining-trial density models after observations and uses them to propose increasingly promising candidates.

A practical distinction is:

- **Sobol:** structured coverage before knowing which regions perform well.
- **TPE:** feedback-driven search that learns from measured performance.

Sobol sampling can be a useful initial design or baseline before an adaptive method such as TPE takes over. For a fixed-dimensional numerical search space, Sobol can provide broad coverage; for conditional spaces with categorical branches, TPE is usually the more natural fit. See [Sobol sequences and quasi-Monte Carlo](../sobol/index.md) for the sequence construction, Optuna example and a fuller comparison.

## 9. TPE and related methods

| Method | Main idea | Typical distinction |
|---|---|---|
| Random search | Sample configurations from the search space | Simple baseline; does not learn from previous scores. |
| Gaussian-process Bayesian optimization | Model `p(y | x)` with a probabilistic surrogate | Often appealing for lower-dimensional, relatively smooth spaces. |
| TPE | Model `p(x | y)` with separate densities for better and remaining trials | Convenient for mixed and conditional spaces. |
| CMA-ES | Adapt a sampling distribution using evolutionary search | Useful for continuous, often non-convex optimization. |
| BOHB | Combine TPE-like model-based proposals with Hyperband resource allocation | Designed to use low-fidelity evaluations efficiently. |

## Further reading

- Bergstra, Bardenet, Bengio and Kégl (2011), [Algorithms for Hyper-Parameter Optimization](https://papers.neurips.cc/paper/4443-algorithms-for-hyper-parameter-optimization). The original paper introduces TPE and derives its expected-improvement criterion.
- Bergstra, Yamins and Cox (2013), [Making a Science of Model Search: Hyperparameter Optimization in Hundreds of Dimensions for Vision Architectures](https://proceedings.mlr.press/v28/bergstra13.html). An influential application of TPE to vision model search.
- [Optuna TPESampler documentation](https://optuna.readthedocs.io/en/latest/reference/samplers/generated/optuna.samplers.TPESampler.html). Practical implementation details, conditional examples and sampler options.
- Watanabe (2023), [Tree-Structured Parzen Estimator: Understanding Its Algorithm Components and Their Roles for Better Empirical Performance](https://arxiv.org/abs/2304.11127). An analysis of TPE design choices and practical settings.
- Falkner, Klein and Hutter (2018), [BOHB: Robust and Efficient Hyperparameter Optimization at Scale](https://proceedings.mlr.press/v80/falkner18a.html). A related multi-fidelity optimization approach.

---

*This page describes the standard TPE idea. Details such as the quantile rule, density bandwidths, weighting, startup trials, parallel sampling and multivariate modelling vary between implementations and versions.*
