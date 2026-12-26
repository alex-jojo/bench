---
name: CO-co03-h02
description: |
  **Provisional Skill:**
---

**Provisional Skill:**

When a file path starts with `sdk/src/payments/` (satisfying condition **a**) and contains the directory component `v2` (satisfying **d**) while the filename does **not** end with `.py` (¬**f**), assign the label `@example/quality`. This overrides the default team for payments modules when `v2` is present and the file is not a Python script. 

**Supporting Trajectory ID:** H02  
**Unresolved Alternatives:**  
- Could `v2` in `sdk/src/payments/v2/...` be part of a generated or model directory (which would trigger **c** or **e**)?  
- Does `v2` in non-Python files (e.g., `.ts`) always map to `@example/quality`?  

**Instance-Specific Guidance:**  
Prioritize **d AND ¬f** over **a** when determining team ownership for files in `payments/` directories.
