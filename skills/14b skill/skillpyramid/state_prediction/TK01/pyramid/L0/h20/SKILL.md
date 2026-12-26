---
name: state-prediction-tk01-h20
description: |
  Skill: Valve Action Rules from Trajectory H20
---

### Skill: Valve Action Rules from Trajectory H20

**Observed Rules:**
1. **V2 (B and C comparison):**  
   - **Case:** `B < C` (LOW)  
   - **Delta:** `[0, -1, +1, -1]`  
   - **Evidence:** Step 1 of H20: `[7,7,9,10]` → `[7,6,10,9]`  

2. **V3 (C and D comparison):**  
   - **Case:** `C > D` (HIGH)  
   - **Delta:** `[1, 0, +1, 0]`  
   - **Evidence:** Steps 2, 4, 5, 7, 8 of H20 (e.g., `[7,6,10,9]` → `[8,6,11,9]`)  

3. **V1 (A and B comparison):**  
   - **Case:** `A > B` (HIGH)  
   - **Delta:** `[+1, 0, +1, 0]`  
   - **Evidence:** Step 3 of H20: `[8,6,11,9]` → `[9,6,12,9]`  

**Unresolved Cases:**  
- **V1:** No data for `A == B` (EQUAL) or `A < B` (LOW).  
- **V2:** No data for `B == C` (EQUAL) or `B > C` (HIGH).  
- **V3:** No data for `C == D` (EQUAL) or `C < D` (LOW).  

**Conclusion:**  
The observed rules apply to the tested scenarios. Other cases remain untested and cannot be generalized from this trajectory.
