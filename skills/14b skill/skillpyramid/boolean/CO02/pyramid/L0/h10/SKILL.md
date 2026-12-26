---
name: CO-co02-h10
description: |
  Provisional Skill for Path Labeling
---

### Provisional Skill for Path Labeling

**Observation:**  
When a file path starts with `sdk/tests/` (condition **b**), the correct team label is **`@example/quality`**, not `@example/core`. This is inferred from the submission `H10` where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was incorrectly labeled `@example/core` (feedback: `correct: false`). 

**Rule:**  
If a path starts with `sdk/tests/`, assign it to **`@example/quality`**. This overrides other conditions (e.g., filename ending in `.py`, presence of `models`, etc.), as the ordered evaluation prioritizes **b**.

**Unresolved Alternatives:**  
- The exact mapping of conditions (a, b, c, d, e, f) to labels is not fully specified in the task definition.  
- Other paths under `sdk/tests/` might have exceptions (e.g., `sdk/tests/payments/...` could map to `@example/payments` instead).  

**Supporting Trajectory:**  
- `H10`: `sdk/tests/orders/v1/custom/models/test_dispatch.py` → `@example/quality` (not `@example/core`).  

**Future Guidance:**  
For paths starting with `sdk/tests/`, default to `@example/quality` unless a deeper directory (e.g., `payments`) explicitly overrides it.
