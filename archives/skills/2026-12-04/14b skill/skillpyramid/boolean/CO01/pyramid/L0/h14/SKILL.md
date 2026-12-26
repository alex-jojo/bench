---
name: CO-co01-h14
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation:**  
When the file path starts with `sdk/src/payments/` (satisfying **condition a**), the team is **@example/payments**, regardless of other components like `generated` or `v1`. The presence of `generated` (condition c) does not override this rule.

**Supporting Trajectory:**  
- **H14** confirms that a path starting with `sdk/src/payments/` should map to `@example/payments`, not `@example/quality`.

**Unresolved Alternatives:**  
- If a path includes `generated` **and** `tests/`, it might require re-evaluating conditions (e.g., `b` for tests). However, this case does not involve `tests/`, so **a** remains the decisive rule.

**Instance-Specific Guidance:**  
Prioritize **condition a** (payment module) over other conditions (like `generated` or `v2`). Use `@example/payments` for any path starting with `sdk/src/payments/` or `sdk/tests/payments/`.
