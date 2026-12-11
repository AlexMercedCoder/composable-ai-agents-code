# Chapter 2 baseline: find the knots

This example is intentionally coupled. It mixes evidence retrieval, business meaning, model-like reasoning, policy, and action formatting in one file. It is deterministic so readers can run it without an API key and see the same baseline before the book begins separating responsibilities.

Run it from the repository root:

```bash
PYTHONPATH=src python3 examples/ch02_baseline/run.py
```

## Deliberate knots

- The incident data and the meaning of `amount_due` live in application code.
- The provider name and prompt are hard-coded.
- The policy that requires approval for a refund is prose inside the prompt.
- The action shape is a local dictionary rather than a versioned contract.
- There is no checkpoint, idempotency key, trace, or durable audit record.

The Chapter 2 exercise attempts a provider change, records what breaks, and turns this list into the dependency map that later chapters dismantle.
