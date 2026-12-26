---
name: state-prediction-tk10-h05
description: |
  **Skill:**
---

**Skill:**  
In trajectory **H05**, the following valve behaviors are supported:  
- **V2 (B > C, HIGH):** Apply delta `[1, -1, 0, -1]`. Observed in steps 2 and 4 (before: [8,10,6,9] → after: [9,9,6,8]; before: [9,10,6,8] → after: [10,9,6,7]).  
- **V1 (A = B, EQUAL):** Apply delta `[0, +1, 0, 0]`. Observed in step 3 (before: [9,9,6,8] → after: [9,10,6,8]).  
- **V3 (C < D, LOW):** Apply delta `[0, 0, 0, -1]`. Observed in step 1 (before: [8,10,6,10] → after: [8,10,6,9]).  

Unresolved cases include other comparison cases for these valves (e.g., V1 for HIGH/LOW, V2 for EQUAL/LOW, V3 for HIGH/EQUAL). No evidence rules these out yet.  

This skill is derived from the observed transitions in **H05** and applies to the same instance.
