---
name: state-prediction-tk10-h12
description: |
  Skill: Valve Action Rules from Trajectory H12
---

### Skill: Valve Action Rules from Trajectory H12

**Observed Rules:**
1. **V2 (B-C comparison):**  
   - **EQUAL (B = C):** `[0, -1, 0, +1]` (e.g., step 1: [4,6,6,4] → [4,5,6,5]).  
   - **LOW (B < C):** `[0, 0, 0, +1]` (e.g., step 2: [4,5,6,5] → [4,5,6,6]).  

2. **V3 (C-D comparison):**  
   - **EQUAL (C = D):** `[+1, +1, 0, -1]` (e.g., step 3: [4,5,6,6] → [5,6,6,5]).  

3. **V1 (A-B comparison):**  
   - **LOW (A < B):** `[0, -1, 0, +1]` (e.g., step 4: [5,6,6,5] → [5,5,6,6]).  
   - **EQUAL (A = B):** `[0, +1, 0, 0]` (e.g., step 5: [5,5,6,6] → [5,6,6,6]).  

**Unresolved Cases:**  
- **V1 (A-B comparison):** No evidence for **HIGH (A > B)**.  
- **V2 (B-C comparison):** No evidence for **HIGH (B > C)**.  
- **V3 (C-D comparison):** No evidence for **HIGH (C > D)** or **LOW (C < D)**.  

**Applicability:**  
These rules apply to the observed comparison cases in trajectory H12. Other scenarios (e.g., HIGH comparisons) remain untested and require further validation.  

**Citations:**  
- Trajectory H12 steps 1–5 confirm the above rules for EQUAL/LOW comparisons.
