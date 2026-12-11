# Book-to-repository map

This map keeps every chapter tied to a failure, an implementation change, and observable proof. Paths after Chapter 2 are planned and may move before their first tagged release.

| Chapter | Repository focus | Proof readers produce |
|---|---|---|
| 1. Why composable agents matter | `examples/ch01_scorecard/`, `docs/architecture.md` | Architecture scorecard and adoption decision |
| 2. Build a small agent and find the knots | `examples/ch02_baseline/` | Working baseline, dependency map, failed provider substitution |
| 3. Design seams that teams can test | `contracts/`, `tests/contracts/` | Versioned contracts and substitution tests |
| 4. Ground agents in trusted data and shared meaning | `services/evidence/`, `fixtures/semantics/` | Reconstructable evidence package |
| 5. Choose and evaluate models without coupling the application | `adapters/models/`, `evals/models/` | Provider swap with behavioral acceptance criteria |
| 6. Run agents within clear limits | `runtime/`, `tests/recovery/` | Restartable run with enforced budgets and step limits |
| 7. Create tools and skills that travel | `tools/`, `skills/`, `adapters/mcp/` | One tool and skill used by two runtimes |
| 8. Preserve identity, permissions, and memory | `profiles/`, `policies/`, `memory/` | Portable profile without authority expansion |
| 9. Give repeatable work a portable shape | `workflows/`, `executors/` | Workflow replayed by a second executor |
| 10. Coordinate agents and human decisions | `broker/`, `approvals/`, `examples/change_risk/` | Delegation, exact-action approval, recovery, and recombination |
| 11. Secure, evaluate, observe, and explain agent work | `security/`, `tracing/`, `audit/` | Attack test, trace, and reconstructed decision record |
| 12. Run the portability drill | `drills/portability/`, `scorecards/` | Migration scorecard and documented residual coupling |
| Appendix A | `checklists/` | Reusable review worksheets |
| Appendix B | `case_studies/harnesses/` | Pi and DeepSeek Harness comparison notes and tests |

## Chapter completion rule

A chapter is ready for a `chNN-complete` tag only when:

1. its offline example passes `./verify.sh`;
2. every printed output comes from a committed capture;
3. negative cases and invariants have tests;
4. secrets and local identifiers have been scrubbed;
5. the chapter README states versions, costs, and optional network requirements;
6. the manuscript and repository agree on commands, paths, and output.
