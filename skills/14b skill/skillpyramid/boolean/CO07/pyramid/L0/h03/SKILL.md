---
name: CO-co07-h03
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation:**  
In the example (H03), the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was correctly labeled as `@example/payments`. Despite the path starting with `sdk/tests/` (which might suggest a different team), the presence of the `models` directory component (condition e) and the filename ending in `.py` (condition f) contributed to the label. However, the key factor was the **`models` directory** in the path, which aligns with the team responsible for payment-related models.

**Skill:**  
If the path contains a `models` directory component **and** starts with `sdk/tests/`, the team is `@example/payments`. This overrides the default behavior for test files and aligns with the business logic of payment model testing.

**Evidence:**  
- Trajectory H03 confirms this rule: `models` in the path + `sdk/tests/` prefix → `@example/payments`.  
- Alternative explanations (e.g., filename ending in `.py` or `v2` directory) are unresolved but not contradicted by this single observation.

**Unresolved Alternatives:**  
- Could the presence of `models` alone (without `sdk/tests/`) also map to `@example/payments`?  
- Does `sdk/tests/` with a different directory (e.g., `v1`) map to a different team?  

This rule should be tested with additional trajectories to confirm generalizability.
