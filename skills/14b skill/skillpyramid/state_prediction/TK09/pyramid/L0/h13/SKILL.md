---
name: state-prediction-tk09-h13
description: |
  Skill: Valve Action and Comparison Case Effects
---

### Skill: Valve Action and Comparison Case Effects

**Observed Rules from Trajectory H13:**
1. **V1 (A-B):**  
   - **HIGH (A > B):**  
     - `delta = [0, -1, +1, +1]`  
     - *Example:* Initial `[8,6,3,3]` → After V1: `[8,5,4,4]`  
2. **V2 (B-C):**  
   - **HIGH (B > C):**  
     - `delta = [0, +1, -1, +1]`  
     - *Examples:*  
       - `[8,5,4,4]` → `[8,6,3,5]`  
       - `[8,7,2,6]` → `[8,8,1,7]` (hypothetical)  
3. **V3 (C-D):**  
   - **LOW (C < D):**  
     - `delta = [-1, 0, 0, +1]`  
     - *Examples:*  
       - `[8,7,2,6]` → `[7,7,2,7]`  
       - `[7,8,1,8]` → `[6,8,1,9]`  

**Unresolved Cases:**  
- No evidence for **EQUAL** comparisons (e.g., V1 when A = B, V2 when B = C, V3 when C = D).  
- No evidence for **LOW** (A < B) or **EQUAL** (B = C) for V1/V2.  
- No evidence for **HIGH** (C > D) for V3.  

**Applicability:**  
- The observed rules apply to the specific comparison cases seen in H13.  
- Other cases (e.g., EQUAL, reverse comparisons) require further testing.  

**Note:** Trajectory H13 confirms the effects of V1 (HIGH), V2 (HIGH), and V3 (LOW) but does not rule out alternative behaviors for untested scenarios.
