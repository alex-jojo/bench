---
name: state-prediction-tk07-h02
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

# Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules from Trajectory H02:**
- **V1 (A-B):**
  - **EQUAL (A=B):** `[+1, +1, 0, -1]` (Steps 4-5: A,B↑1, D↓1).
  - **LOW (A < B):** `[0, -1, 0, 0]` (Step 3: B↓1).
- **V2 (B-C):**
  - **HIGH (B > C):** `[0, 0, -1, 0]` (Step 2: C↓1).
- **V3 (C-D):**
  - **EQUAL (C=D):** `[0, +1, +1, 0]` (Step 1: B↑1, C↑1).
  - **HIGH (C > D):** `[+1, -1, +1, 0]` (Step 6: A↑1, B↓1, C↑1).

**Applicability:**  
These rules apply when the specified valve is opened and the comparison case matches the observed conditions (e.g., V1 with A=B). 

**Unresolved Cases:**  
No evidence from H02 supports other comparison cases (e.g., V1 with A > B, V2 with B=C, V3 with C < D). Alternative explanations for these cases remain possible. 

**Note:** Trajectory H02 confirms these deltas but does not rule out other valve behaviors in untested scenarios.
