# Awesome Design Patterns

Select a dispatch strategy without changing queue storage.

## Decision

Use a caller-supplied ordering strategy for independent policies such as shortest job or earliest deadline. Consider State when the object itself changes behavior after a transition.

## Reading path

1. [Compare strategies](https://refactoring.guru/design-patterns/strategy)
2. [Study state transitions](https://refactoring.guru/design-patterns/state)
3. [Explore key functions](https://docs.python.org/3/library/functions.html#sorted)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def dispatch(jobs, priority):
    return min(jobs, key=priority, default=None)


def shortest(job):
    return job[0]


def earliest(job):
    return job[1]

assert dispatch([(1,8),(2,3)],shortest) == (1,8)
assert dispatch([(1,8),(2,3)],earliest) == (2,3)
assert dispatch([],shortest) is None
```

## Limitations

Jobs are pairs of duration and deadline. This illustration does not model starvation or preemption. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
