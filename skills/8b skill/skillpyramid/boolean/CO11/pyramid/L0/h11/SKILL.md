---
name: CO-co11-h11
description: |
  The observations indicate that when a path starts with `sdk/tests/` (condition b), the correct team is **@example/sdk-tooling**, not **@example/quality** as previously submitted. This rules out the assumption that condition b maps to quality. The presence of `generated` and `models` directories (condition 3) is irrelevant here, as condition b is evaluated first. The filename ending in `.ts` (fact f) also does not affect the outcome.
---

The observations indicate that when a path starts with `sdk/tests/` (condition b), the correct team is **@example/sdk-tooling**, not **@example/quality** as previously submitted. This rules out the assumption that condition b maps to quality. The presence of `generated` and `models` directories (condition 3) is irrelevant here, as condition b is evaluated first. The filename ending in `.ts` (fact f) also does not affect the outcome. 

**Skill**: If the path begins with `sdk/tests/`, the team is **@example/sdk-tooling**. This is supported by the example where the incorrect submission of **@example/quality** was invalidated, confirming that condition b maps to the tooling team. 

**Unresolved**: The mapping of condition 3 (directories like `generated`, `v2`, or `models`) to other labels remains untested, as no examples in the trajectory trigger this condition.
