---
name: CO-co02-h10
description: |
  Skill: Path-based Team Assignment for SDK Tests
---

### Skill: Path-based Team Assignment for SDK Tests

**Observation:**  
For paths starting with `sdk/tests/` (condition **b**), the team is **@example/quality**, **regardless of other components** like `models` or `.py` files. This overrides other potential conditions (e.g., `models` in the path or `.py` filename) that might otherwise map to **@example/sdk-tooling**.

**Evidence:**  
- Trajectory **H10** shows that a path starting with `sdk/tests/` (`sdk/tests/orders/v1/custom/models/test_dispatch.py`) was incorrectly labeled **@example/core**.  
- The correct label is **@example/quality**, as condition **b** (path starts with `sdk/tests/`) is the first true condition in the evaluation order.  

**Unresolved Alternatives:**  
- If **condition b** were not true (e.g., path starts with `sdk/src/`), further checks (e.g., `models` or `.py`) would determine the label.  
- However, in this instance, **condition b** is definitive for paths in `sdk/tests/`.  

**Instance-specific Guidance:**  
Always prioritize **condition b** (paths starting with `sdk/tests/`) and assign **@example/quality**. Other conditions (e.g., `models` or `.py`) are irrelevant for this category.  

**Example:**  
- `sdk/tests/...` → **@example/quality**  
- `sdk/src/payments/...` → **@example/payments** (via condition a)  
- `.../models/...` or `.py` files → Only relevant if **condition b** is false.
