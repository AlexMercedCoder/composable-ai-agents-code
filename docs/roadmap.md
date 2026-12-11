# Implementation roadmap

## Phase 0: Repository foundation

- Public repository, license, contribution policy, security policy, and CI.
- Python 3.12 package and one-command offline verification.
- Book-to-repository map and architecture vocabulary.
- Deterministic Chapter 2 baseline with deliberate coupling.

## Phase 1: Contracts and evidence

- Formal JSON Schema artifacts for evidence, model requests, actions, run limits, and results.
- Contract versioning and compatibility tests.
- Governed evidence service with provenance, freshness, and semantic definitions.
- Reproducible fixtures for the ambiguous-revenue exercise.

## Phase 2: Models and runtime

- Provider-neutral request contract with explicit extension fields.
- OpenAI, Anthropic, and local OpenAI-compatible adapters.
- Portable evaluation cases for factuality, adherence, safety, cost, and latency.
- Minimal harness with step, token, time, and spending limits.
- Durable checkpoints, idempotency, and restart tests.

## Phase 3: Tools, identity, and workflows

- MCP tool server and client adapters.
- Portable skill package format and examples.
- Agent profile, delegated authorization, memory trust labels, and policy checks.
- Workflow format, deterministic executor, and second runtime adapter.

## Phase 4: Coordination and operations

- Capability registry and policy-based executor selection.
- Exact-action approval contract with expiry and change detection.
- Duplicate prevention and partial-completion reconciliation.
- OpenTelemetry-compatible traces and durable audit records.
- Change-risk application assembled from existing capabilities.

## Phase 5: Portability drill and publication

- Model-provider and runtime migration drill.
- Migration scorecard covering behavior, authority, evidence, cost, latency, and maintenance.
- Chapter start and completion tags.
- Frozen dependency locks and captures for each manuscript edition.
- Final security, license, accessibility, and freshness review.
