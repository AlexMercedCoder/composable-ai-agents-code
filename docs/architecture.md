# Reference architecture

The repository organizes an agentic platform around four responsibilities. These are architectural concerns, not a requirement for four deployed services.

## Data and semantics

This responsibility supplies governed facts, provenance, freshness, business meaning, and access policy. The agent should be able to explain which evidence and definitions supported a conclusion.

## Models and routing

This responsibility selects a hosted or local model by task, policy, quality, latency, cost, and data-handling rules. A stable request shape does not imply behavioral equivalence, so every substitution runs a portable evaluation suite.

## Harnesses and brokers

The harness executes an agent loop within limits. The broker discovers capabilities, chooses an executor, delegates work, preserves authority and budgets, and coordinates recovery when work crosses runtimes.

## Cross-cutting contract plane

Versioned contracts carry tools, skills, profiles, workflows, approvals, traces, and audit evidence across the other responsibilities. Contracts preserve the differences that matter instead of forcing every provider into the least capable common denominator.

## Six assessment properties

- **Replaceable:** a component can change without rebuilding unrelated parts.
- **Inspectable:** people can see the inputs, outputs, policies, and decisions that matter.
- **Portable:** durable definitions and artifacts can move between compatible environments.
- **Bounded:** authority, cost, time, and operational limits are enforced outside the model.
- **Grounded:** claims and actions can be traced to governed facts and definitions.
- **Auditable:** a later reviewer can reconstruct who requested work, what evidence and policy applied, what was approved, and what changed.

The package in `src/composable_agents/` starts with types for these assessments and the evidence, action, limit, and result records that later chapters refine.
