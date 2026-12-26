---
name: state-prediction-tk12-h17
description: |
  Skill: Valve Action Effects from Observed Trajectory H17
---

### Skill: Valve Action Effects from Observed Trajectory H17

**Supported Rules:**
1. **V3 (C-D Valve) - EQUAL Case:**  
   - When **C = D**, opening **V3** increases **C** by 1 and leaves others unchanged: `[0, 0, +1, 0]`.  
   - *Evidence:* Step 1 (`[2,7,2,2]` → `[2,7,3,2]`), Step 5 (`[1,9,2,2]` → `[1,9,3,2]`).

2. **V3 (C-D Valve) - HIGH Case:**  
   - When **C > D**, opening **V3** increases **B** by 1 and decreases **C** by 1: `[0, +1, -1, 0]`.  
   - *Evidence:* Step 2 (`[2,7,3,2]` → `[2,8,2,2]`), Step 4 (`[1,8,3,2]` → `[1,9,2,2]`).

3. **V1 (A-B Valve) - LOW Case:**  
   - When **A < B**, opening **V1** decreases **A** by 1 and increases **C** by 1: `[-1, 0, +1, 0]`.  
   - *Evidence:* Step 3 (`[2,8,2,2]` → `[1,8,3,2]`).

**Unresolved Cases:**  
- **V1 (A-B Valve):** No observed data for **EQUAL** (A=B) or **HIGH** (A>B) cases.  
- **V3 (C-D Valve):** No observed data for **LOW** (C < D) case.  
- **V2 (B-C Valve):** No steps in the trajectory involve V2, so its rules are entirely untested.

**Conclusion:**  
The trajectory confirms specific effects for **V1 (LOW)** and **V3 (EQUAL/HIGH)**. Other valve/comparison combinations remain unverified and require further testing.
