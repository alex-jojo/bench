---
name: state-prediction-tk09-h11
description: |
  Skill: Valve Action Outcomes from Trajectory H11
---

### Skill: Valve Action Outcomes from Trajectory H11

**Observed Rules (Tested Cases):**  
1. **V2 (B-C EQUAL):**  
   - **Delta:** `[A-1, B0, C+1, D0]`  
   - *Evidence:* Step 1 of H11: `[6,4,4,8]` → `[5,4,5,8]`  

2. **V2 (B < C):**  
   - **Delta:** `[A0, B0, C0, D+1]`  
   - *Evidence:* Step 2 of H11: `[5,4,5,8]` → `[5,4,5,9]`  

3. **V3 (C < D):**  
   - **Delta:** `[A-1, B0, C0, D+1]`  
   - *Evidence:* Step 3 of H11: `[5,4,5,9]` → `[4,4,5,10]`  

4. **V1 (A = B):**  
   - **Delta:** `[A0, B0, C-1, D0]`  
   - *Evidence:* Step 4 of H11: `[4,4,5,10]` → `[4,4,4,10]`  

**Unresolved Cases:**  
- **V2 (B > C):** No observed data.  
- **V1 (A ≠ B):** Not tested (e.g., HIGH/LOW cases).  
- **V3 (C = D or C > D):** Not tested.  

**Conclusion:**  
The tested rules align with the trajectory’s steps. Untested scenarios (e.g., V2 in HIGH, V1 in LOW) remain **plausible but unconfirmed**. Avoid assuming universal rules from single examples.  

---  
*Trajectory ID: H11*  
*Observations: Steps 1–4 confirm deltas for V2 (EQUAL/LOW), V3 (LOW), and V1 (EQUAL).*
