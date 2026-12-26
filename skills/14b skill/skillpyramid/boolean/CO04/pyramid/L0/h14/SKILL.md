---
name: CO-co04-h14
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation:**  
When a file path starts with `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**, even if the path includes other components like `generated` or `v1`. The presence of `tests/` (condition **b**) or `generated` (condition **c**) does not override condition **a** when evaluating in order.

**Supporting Trajectory ID:** H14  
**Unresolved Alternatives:**  
- If the file were in `sdk/src/payments/` (not `tests/`), condition **a** would still apply.  
- If the file were in `sdk/tests/` but not under `payments/`, condition **b** might map to a different team (e.g., `@example/core`).  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over **b** or **c**. Test files under `payments/` are owned by `@example/payments`.
