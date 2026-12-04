---
name: state-prediction-tk05-h07
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Supported Rules from Trajectory H07:**

1. **V1 (A-B):**  
   - **HIGH (A > B):** Decrease A by 1, increase B by 1.  
     *Observed in steps 2 and 5 of H07.*  
   - **LOW (A < B):** Decrease A by 1, leave B unchanged.  
     *Observed in step 6 of H07.*  

2. **V2 (B-C):**  
   - **LOW (B < C):** Increase B and C by 1 each.  
     *Observed in step 4 of H07.*  

3. **V3 (C-D):**  
   - **LOW (C < D):** Increase C and D by 1 each.  
     *Observed in steps 1 and 3 of H07.*  

**Unresolved Cases:**  
- **V1 (EQUAL):** No data on A = B.  
- **V2 (HIGH):** No data on B > C.  
- **V3 (HIGH/EQUAL):** No data on C ≥ D.  

**Applicability:**  
The rules apply to the observed comparison states in H07. Other cases remain untested and cannot be ruled out.  

**Evidence:**  
- Trajectory H07 confirms the above changes for the tested conditions.  
- No contradictions found in the steps.  

**Note:** This skill is provisional and limited to the observed comparisons in the provided trajectory.
