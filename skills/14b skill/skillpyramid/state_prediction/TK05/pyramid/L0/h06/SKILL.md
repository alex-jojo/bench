---
name: state-prediction-tk05-h06
description: |
  Skill: Valve Action Rules from Trajectory H06
---

### Skill: Valve Action Rules from Trajectory H06

**Observed Rules:**
1. **V3 (C-D) when HIGH (C > D):**  
   - Delta: `[0, -1, 0, -1]`  
   - *Evidence:* Step 1: `[5,8,7,3]` → `[5,7,7,2]` (C=7 > D=3).  

2. **V2 (B-C) when EQUAL (B = C):**  
   - Delta: `[-1, 0, +1, -1]`  
   - *Evidence:* Step 2: `[5,7,7,2]` → `[4,7,8,1]` (B=7 = C=7).  

3. **V2 (B-C) when LOW (B < C):**  
   - Delta: `[+1, 0, +1, 0]`  
   - *Evidence:* Steps 3 and 5: `[4,7,8,1]` → `[5,7,9,1]` and `[4,7,10,1]` → `[5,7,11,1]` (B < C in both cases).  

4. **V1 (A-B) when LOW (A < B):**  
   - Delta: `[-1, 0, +1, 0]`  
   - *Evidence:* Step 4: `[5,7,9,1]` → `[4,7,10,1]` (A=5 < B=7).  

**Unresolved Cases:**  
- **V1 (A-B) when HIGH (A > B) or EQUAL (A = B):** No observed evidence.  
- **V2 (B-C) when HIGH (B > C):** No observed evidence.  
- **V3 (C-D) when LOW (C < D) or EQUAL (C = D):** No observed evidence.  

**Conclusion:** The observed rules apply to the tested scenarios. Other cases remain untested and cannot be ruled out. Trajectory H06 confirms the validity of the listed deltas under their respective conditions.
