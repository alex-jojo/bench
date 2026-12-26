---
name: CO-co02-h06
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation:**  
Paths starting with `sdk/tests/` are consistently assigned to `@example/quality`, even if they contain other elements like `v2`, `models`, or `.py` files. The presence of these elements does not override the primary condition of starting with `sdk/tests/`.

**Supporting Trajectory ID:**  
- H06: Path `sdk/tests/orders/v2/custom/models/test_dispatch.py` → Correctly labeled `@example/quality`.

**Guidance for Future Cases:**  
- If a path starts with `sdk/tests/`, assign it to `@example/quality` **without further checks**.  
- Unresolved alternatives: Whether other conditions (e.g., `v2`, `models`, or `.py`) influence this assignment remain untested. However, the evidence rules out the need for them in this specific case.
