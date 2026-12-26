---
name: state-prediction-tk07-h09
description: |
  Skill: Valve Action Rules from Trajectory H09
---

### Skill: Valve Action Rules from Trajectory H09

**Observed Rules:**
1. **V2 (B-C comparison):**  
   - **EQUAL (B == C):** `[-1, 0, 0, +1]` (A-1, D+1)  
   - **LOW (B < C):** `[-1, +1, -1, 0]` (A-1, B+1, C-1)  

2. **V1 (A-B comparison):**  
   - **HIGH (A > B):** `[0, -1, +1, 0]` (B-1, C+1)  

3. **V3 (C-D comparison):**  
   - **LOW (C < D):** `[0, -1, 0, 0]` (B-1)  

**Applicability:**  
- These deltas apply when the specified valve is opened and the comparison matches the observed case (e.g., V2's EQUAL/LOW, V1's HIGH, V3's LOW).  
- **Untested Cases:** Rules for V1 (EQUAL/LOW), V2 (HIGH), and V3 (EQUAL/HIGH) are not confirmed here.  

**Evidence from H09:**  
- Steps 1–2 confirm V2's EQUAL case.  
- Steps 5–8 confirm V2's LOW case.  
- Step 3 confirms V1's HIGH case.  
- Steps 4, 6–7 confirm V3's LOW case.  

**Unresolved Cases:**  
- No evidence rules out alternative deltas for untested comparison cases.  
- Example: If V2 is opened when B > C (HIGH), the delta is unknown.  

**Conclusion:**  
Use the tested deltas for V1/V2/V3 in their observed comparison cases. Avoid assuming untested rules (e.g., V3's HIGH case).
