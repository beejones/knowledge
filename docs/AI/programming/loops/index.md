---
title: "Programming loops: repetition, iteration and agent cycles"
description: "A practical guide to for-loops, while-loops, iteration patterns, loop control, common bugs and the feedback loops used by AI agents."
tags:
  - programming
  - loops
  - iteration
  - control-flow
  - ai-programming
  - ai-agents
---

# Programming loops: repetition, iteration and agent cycles

A **loop** is a control-flow structure that repeats a block of instructions. Instead of writing the same operation many times, a program describes what should be repeated and when repetition should stop. Loops are fundamental to ordinary application code, data processing, simulations, services and AI agents.

The central idea is simple: **do some work, check whether to continue, and repeat while the continuation condition is satisfied.** The details of when that condition is checked distinguish the main loop types.

![A flowchart showing a loop: initialise, check the condition, execute the body, update state and repeat until the condition is false.](images/loop-flow.svg)

## The main kinds of loops

### `for`: iterate over a sequence

A `for` loop is commonly used when processing each item in a collection, or when iterating over a known range.

```python
languages = ["Python", "Rust", "JavaScript"]

for language in languages:
    print(language)
```

The loop body runs once for each item. The iteration mechanism supplies the next item and ends the loop when there are no more items. This style is often called **for-each** or **foreach** iteration.

A counted loop is useful when the index itself matters:

```python
for index in range(5):
    print(index)
```

### `while`: repeat while a condition is true

A `while` loop is appropriate when the number of repetitions is not known in advance. The condition is checked before each iteration, so the body may run zero times.

```python
attempts = 0

while attempts < 3:
    print("Trying...")
    attempts += 1
```

The body must make progress towards a stopping condition, or otherwise arrange for the condition to become false. If it does not, the program may enter an infinite loop.

### `do-while`: execute at least once

Some languages provide a `do-while` or `repeat-until` construct. It checks the condition after executing the body, guaranteeing at least one execution. In Python there is no built-in `do-while` statement; the same behaviour can be expressed with `while True` and an explicit `break`.

```python
while True:
    answer = input("Enter yes or no: ").strip().lower()
    if answer in {"yes", "no"}:
        break
```

## Loop control

Most languages provide ways to alter the normal flow through a loop:

- **`break`** exits the nearest enclosing loop immediately.
- **`continue`** skips the remainder of the current iteration and proceeds to the next one.
- **`return`** exits the containing function, which also ends any loops inside it.
- **A loop condition** controls whether another iteration should begin.

Use these controls to make the stopping behaviour clear. Deeply nested loops with many exits can be difficult to reason about; extracting a helper function or using a clearer condition often improves readability.

## Iteration patterns

### Accumulation

Build a result as each item is processed, for example summing values or collecting matching records.

```python
values = [4, 7, 2]
total = 0

for value in values:
    total += value

print(total)  # 13
```

### Searching

Stop as soon as the desired item is found. This avoids unnecessary work when the remaining items do not matter.

```python
names = ["Ada", "Grace", "Katherine"]
target = "Grace"

for name in names:
    if name == target:
        print("Found it")
        break
```

### Filtering

Process only items that satisfy a predicate. In some languages this is expressed with a loop; in others, collection methods or comprehensions provide a more concise alternative.

### Nested loops

A loop inside another loop is a **nested loop**. It is useful for grids, tables, pairwise comparisons and multi-dimensional data. Be aware that a loop with `n` iterations inside another loop with `m` iterations may perform roughly `n × m` operations. Several nested loops can therefore become expensive as input sizes grow.

## Iterators and generators

A collection is a data structure; an **iterator** is an object or mechanism that supplies its elements one at a time. Iteration separates the consumer (the loop) from the way values are produced. A generator can produce values lazily, which is useful when a dataset is large, streamed or computed on demand.

In Python, a function containing `yield` creates a generator:

```python
def countdown(start):
    while start > 0:
        yield start
        start -= 1

for number in countdown(3):
    print(number)
```

Only the next requested value needs to be produced. This can reduce memory use compared with building a complete list first.

## Common loop bugs and how to avoid them

### Infinite loops

An infinite loop is sometimes intentional, such as a server waiting for requests, but it needs a deliberate exit or cancellation mechanism. For ordinary loops, verify that each iteration changes the state relevant to the condition, or that a clear exit path exists.

### Off-by-one errors

A boundary condition may run one time too many or too few. Check whether the end of a range is inclusive or exclusive, and test the smallest and largest expected inputs. In Python, `range(5)` produces `0` through `4`, not `5`.

### Mutating a collection while iterating

Removing or inserting elements in the collection being traversed can cause items to be skipped or processed unexpectedly. A common solution is to iterate over a copy, build a new collection, or use a dedicated filtering operation.

### Unbounded work

A loop that processes external input, retries network calls or invokes a model should have sensible limits. Consider a maximum iteration count, deadline, cancellation signal, backoff policy and clear failure result.

## Loops in AI agents

An AI agent often uses a loop that is more involved than a conventional `for` or `while` statement. The runtime prepares context, calls a model, interprets the response, executes an allowed tool, observes the result and then decides whether another model call is needed.

![An AI agent loop: receive a goal, call the model, check for a tool action, execute it, observe the result and continue until the task is complete or stopped.](images/agent-loop.svg)

A simplified version is:

```python
state = start_task()

while not state.is_complete():
    response = model.generate(state.context)

    if response.requests_tool:
        result = execute_if_allowed(response.tool_call)
        state.add_observation(result)
    else:
        state.add_response(response)
        state.mark_complete()
```

This is conceptual pseudocode: real systems need structured tool-call handling, permission checks, error handling, timeouts, context management and robust completion criteria. The loop is controlled by the **agent harness**, not by the model acting independently. See [AI model harnesses](../model-harness/index.md) for a deeper explanation of that runtime.

Agent loops need particularly careful bounds. A model can repeatedly request tools, misinterpret a result or fail to recognise that a task is complete. Production systems therefore commonly enforce iteration and time budgets, limit retries, support cancellation, require approval for consequential actions and verify outcomes independently.

## Event loops and asynchronous programming

An **event loop** is a runtime mechanism that waits for events and schedules work when tasks are ready to proceed. It is common in asynchronous applications, network servers and user interfaces. Unlike a simple loop that performs one fixed sequence of steps, an event loop coordinates many operations that may be waiting for input or I/O.

Asynchronous code can improve responsiveness when tasks spend time waiting on network or disk operations. It does not automatically make CPU-intensive work faster, and concurrency introduces its own concerns: shared state, cancellation, ordering and error propagation.

## Choosing the right loop

| Situation | A good starting point |
|---|---|
| Process every item in a collection | `for` / foreach |
| Repeat until a state changes | `while` |
| Run the body at least once | `do-while`, or an explicit loop with `break` |
| Produce a large or streaming sequence | Iterator or generator |
| Wait for and schedule asynchronous work | Event loop / async runtime |
| Let an AI agent act, observe and reassess | Bounded agent control loop |

Prefer the simplest structure that makes the stopping condition obvious. A loop should communicate what repeats, what changes between iterations and what guarantees that the work eventually ends.

## Key takeaway

Loops are the basic mechanism for repetition in software. `for` loops naturally traverse sequences; `while` loops repeat based on a condition; iterators produce values; event loops coordinate asynchronous tasks; and agent loops connect model decisions with tool execution and feedback. In every case, reliable loop design depends on clear progress, explicit stopping rules and appropriate limits.
