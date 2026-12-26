---
name: CO-co02-h09
description: |
  **Skill:**
---

**Skill:**  
When a file path starts with `sdk/src/payments/` (satisfying condition **a**), the owning team is **@example/payments**, regardless of other components like `generated`, `models`, or `v2`. The presence of these subdirectories does not override the primary `payments` module designation.  

**Supporting Trajectory ID:** H09  
**Unresolved Alternative:** While `generated`, `models`, and `v2` might suggest tooling or infrastructure concerns, the explicit `payments` directory in `sdk/src/` takes precedence per the rules. The default `@example/core` is only used if none of the conditions apply.  

**Future Guidance:**  
Always prioritize condition **a** (immediate `payments` directory under `sdk/src/`) for labeling. Subdirectories like `generated` or `models` do not change the module ownership.
