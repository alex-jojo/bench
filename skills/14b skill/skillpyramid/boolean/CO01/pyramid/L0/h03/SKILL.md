---
name: CO-co01-h03
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., satisfies **condition a**), the team is **@example/payments**. This overrides other conditions like `generated`, `v2`, or `models` (conditions c/d/e) because condition a is evaluated first.  

**Evidence:**  
- Trajectory H03: Path `sdk/tests/payments/v2/generated/...` satisfies **condition a** (directory after `sdk/tests/` is `payments`). The correct label is **@example/payments**, not `@example/core` as submitted.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`, `v2`, or `models` (conditions c/d/e) map to other teams (e.g., `@example/sdk-tooling` or `@example/quality`). These would require additional examples to resolve.  

**Instance-Specific Guidance:**  
Prioritize **condition a** (payments directory directly under `sdk/src/` or `sdk/tests/`). Only fall back to other conditions if **a** is false.
