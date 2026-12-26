---
name: CO-co03-h10
description: |
  **Skill:**
---

Delegate file path team ownership evaluation to the ordered-path-evaluation skill, which systematically applies conditions a-f in sequence to determine the correct team label.

**Evidence:**  
- Trajectory H10: The path `sdk/tests/payments/v1/generated/models/test_refund.py` was correctly assigned to `@example/core` by ordered-path-evaluation, prioritizing condition b (test path) and c/e/f (generated/models/.py) over condition a (payments directory).

**Unresolved Alternatives:**  
- The ordered-path-evaluation skill explicitly defines evaluation order, resolving ambiguities about condition priority (e.g., `v2` vs. `generated/models`).

**Instance-Specific Guidance:**  
Use ordered-path-evaluation to determine team ownership for all file paths. This replaces manual condition checks with the shared logic for consistency and accuracy.

[reuse skill: ordered-path-evaluation | when: evaluating file path team ownership | provides: @example/payments, @example/quality, @example/sdk-tooling, or @example/core]
