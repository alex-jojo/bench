---
name: CO-co07-h01
description: |
  The file path `sdk/src/payments/v1/generated/models/refund.py` satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`), which maps to the team `@example/payments`. The submission of `@example/quality` was incorrect, confirming that the correct team is `@example/payments`.
---

The file path `sdk/src/payments/v1/generated/models/refund.py` satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`), which maps to the team `@example/payments`. The submission of `@example/quality` was incorrect, confirming that the correct team is `@example/payments`.

**Skill:**  
If the path starts with `sdk/src/payments/` (immediately after `sdk/src/`), the team is `@example/payments`. This overrides other conditions (e.g., `generated`, `models`, or `v2` directories).  
**Unresolved alternative:** If the path includes `generated` or `models` directories, but also starts with `sdk/src/payments/`, the team remains `@example/payments`.  
**Instance-specific guidance:** Always prioritize condition a first, as it takes precedence over other conditions.
