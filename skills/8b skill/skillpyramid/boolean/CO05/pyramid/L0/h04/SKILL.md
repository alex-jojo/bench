---
name: CO-co05-h04
description: |
  The observation indicates that the path `sdk/tests/payments/v1/generated/models/test_refund.py` meets **condition a** (the directory after `sdk/tests/` is `payments`), which maps to the `@example/payments` team. The submitted label `@example/core` was incorrect, confirming that the correct team is `@example/payments`.
---

The observation indicates that the path `sdk/tests/payments/v1/generated/models/test_refund.py` meets **condition a** (the directory after `sdk/tests/` is `payments`), which maps to the `@example/payments` team. The submitted label `@example/core` was incorrect, confirming that the correct team is `@example/payments`. 

**Skill**: When a path starts with `sdk/tests/payments/`, the team is `@example/payments` (condition a). This is supported by the example, where the path satisfies condition a, and the correct label aligns with this rule. Unresolved: Other conditions (e.g., `b`, `c`, `e`) may apply in different contexts, but this instance confirms condition a takes precedence. 

**Instance-specific guidance**: Prioritize condition a for paths starting with `sdk/tests/payments/`.
