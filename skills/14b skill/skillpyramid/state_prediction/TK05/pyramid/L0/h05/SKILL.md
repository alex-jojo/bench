---
name: state-prediction-tk05-h05
description: |
  Skill: Valve Action Rules from Trajectory H05
---

### Skill: Valve Action Rules from Trajectory H05

**Supported Rules:**
1. **V1 (A-B) - HIGH (A > B):**  
   - Change vector: `[-1, +1, 0, +1]`  
   - Observed in step 1: `[5,2,2,10]` → `[4,3,2,11]`.  
   - A (5) > B (2) → HIGH → A decreases, B increases, D increases.

2. **V3 (C-D) - LOW (C < D):**  
   - Change vector: `[0, -1, +1, +1]`  
   - Observed in steps 2–3:  
     - Step 2: `[4,3,2,11]` → `[4,2,3,12]` (B decreases, C/D increase).  
     - Step 3: `[4,2,3,12]` → `[4,1,4,13]` (B decreases, C/D increase).

3. **V2 (B-C) - LOW (B < C):**  
   - Change vector: `[+1, 0, +1, 0]`  
   - Observed in step 4: `[4,1,4,13]` → `[5,1,5,13]` (A/C increase, B/D unchanged).

**Unresolved Cases:**  
- Other comparison cases (EQUAL, opposite inequalities) for any valve are **untested** in this trajectory.  
- No evidence rules out alternative change vectors for unobserved cases (e.g., V1 on EQUAL, V3 on HIGH, etc.).  

**Citations:**  
- Trajectory H05 steps 1–4 confirm the above rules.  
- All changes align with the public valve assignments and feedback semantics.
