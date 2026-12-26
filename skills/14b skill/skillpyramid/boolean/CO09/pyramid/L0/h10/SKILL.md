---
name: CO-co09-h10
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation:**  
Files containing `generated` or `models` directories in their path are owned by `@example/sdk-tooling`. The presence of these directories overrides other conditions (e.g., `.py` filename or `sdk/src/` prefix) for team assignment.

**Supporting Trajectory:**  
- **H10:** Path `sdk/src/orders/v1/generated/models/dispatch.py` includes `generated` and `models` directories. The submitted label `@example/core` was incorrect, confirming that `@example/sdk-tooling` is the correct team for such paths.

**Unresolved Alternatives:**  
- If a file contains both `generated` and `models`, does it still map to `@example/sdk-tooling`? (No evidence to rule out other teams in this case.)  
- Could `v2` directories (if present) override this rule? (Unconfirmed; no trajectory data includes `v2` in this context.)  

**Instance-Specific Guidance:**  
Prioritize `generated` or `models` directories in the path for `@example/sdk-tooling`. Ignore filename extensions (e.g., `.py`) or `sdk/src/` prefixes unless no other conditions apply.
