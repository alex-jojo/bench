---
name: state-prediction-tk05-h19
description: |
  Skill: Valve Action Rules from Trajectory H19
---

### Skill: Valve Action Rules from Trajectory H19

**Supported Rules:**
- **V1 (A/B comparison):**
  - **HIGH (A > B):** `[-1, +1, 0, +1]`  
    (A decreases, B increases, D increases).
  - **LOW (A < B):** `[-1, 0, +1, 0]`  
    (A decreases, C increases).
- **V3 (C/D comparison):**  
  - **LOW (C < D):** `[0, -1, +1, +1]`  
    (B decreases, C and D increase).
- **V2 (B/C comparison):**  
  - **LOW (B < C):** `[+1, 0, +1, 0]`  
    (A and C increase).

**Observations from H19:**  
- V1’s HIGH/LOW deltas are confirmed by steps 1, 3–5.  
- V3’s LOW delta is confirmed by steps 2 and 6.  
- V2’s LOW delta is confirmed by step 7.

**Unresolved Cases:**  
- V1’s EQUAL case (A = B) and V2/V3’s HIGH/EQUAL cases are untested.  
- No evidence rules out alternative deltas for unobserved scenarios.  

**Applicability:**  
Use the above rules for the observed cases. Avoid assuming deltas for untested conditions (e.g., V1 on EQUAL, V2/V3 on HIGH).
