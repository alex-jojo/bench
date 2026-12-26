---
name: CO-co04-h20
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Rule:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign `@example/payments`.  

**Supporting Evidence:**  
- Trajectory H20: Path `sdk/src/payments/v1/custom/models/refund.py` was correctly labeled `@example/payments` because it satisfies condition **a** (the directory after `sdk/src/` is `payments`).  

**Unresolved Alternatives:**  
- Other paths matching conditions **c**, **d**, or **e** (e.g., containing `generated`, `v2`, or `models` directories) may require further testing to confirm their team assignments.  
- The presence of `models` in this path does not override condition **a**, as **a** is evaluated first.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over other conditions. Do not assume `models` or `v2` directories change the team assignment unless **a** is false.
