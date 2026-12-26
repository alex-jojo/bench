---
name: state-prediction-tk05-h07
description: |
  Skill: Valve Action Rules from Trajectory H07
---

### Skill: Valve Action Rules from Trajectory H07

**Observed Rules:**
- **V1 (A-B):**
  - **HIGH (A > B):** `[-1, +1, 0, +1]`  
    *(Example: Step 2, Step 5)*
  - **LOW (A < B):** `[-1, 0, +1, 0]`  
    *(Example: Step 6)*
- **V2 (B-C):**
  - **LOW (B < C):** `[+1, 0, +1, 0]`  
    *(Example: Step 4)*
- **V3 (C-D):**
  - **LOW (C < D):** `[0, -1, +1, +1]`  
    *(Example: Step 1, Step 3)*

**Unresolved Cases:**
- **V1 (A-B):** EQUAL case (no evidence).
- **V2 (B-C):** HIGH (B > C) and EQUAL cases (no evidence).
- **V3 (C-D):** HIGH (C > D) and EQUAL cases (no evidence).

**Application:**  
When a valve is opened, compare its assigned tanks. Use the observed delta vectors for the corresponding comparison case. If the comparison case is untested (e.g., EQUAL), the rule remains **unresolved** and cannot be applied definitively. Trajectory H07 confirms the rules for the observed cases but does not test others.
