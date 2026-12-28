---
name: state-prediction-tk06-h04
description: |
  **Skill: Valve Delta Rules from Trajectory H04**
---

**Skill: Valve Delta Rules from Trajectory H04**  
Based on trajectory H04, the following rules are supported:  

1. **Valve V2 (B & C):**  
   - **Comparison HIGH (B > C):** Delta = `[0, 0, +1, -1]`  
     - Applied when B > C (e.g., step 3: B=12, C=7 → C+1, D-1).  
   - **Comparison EQUAL (B = C):** Delta = `[+1, 0, 0, 0]`  
     - Applied when B = C (e.g., step 8: B=12, C=12 → A+1).  

2. **Valve V3 (C & D):**  
   - **Comparison LOW (C < D):** Delta = `[0, +1, 0, -1]`  
     - Applied when C < D (e.g., step 1: C=7, D=10 → B+1, D-1).  

**Unverified Cases:**  
- **V2 Comparison LOW (B < C):** No evidence in H04.  
- **V3 Comparisons HIGH (C > D) or EQUAL (C = D):** No observed data.  
- **V1 (A & B):** No steps in H04; rules cannot be inferred.  

**Evidence Rules Out:**  
- Valves V1 and V3 do not trigger changes outside their assigned tanks in H04.  
- For V2, the delta for HIGH and EQUAL cases is consistent with observed steps.  

**Trajectory ID:** H04  
**Observations:**  
- Steps 1–7 confirm V3's LOW case delta and V2's HIGH/EQUAL case deltas.  
- Step 8 shows V2's EQUAL case delta.  

**Note:** Untested cases may require additional trajectories for validation.
