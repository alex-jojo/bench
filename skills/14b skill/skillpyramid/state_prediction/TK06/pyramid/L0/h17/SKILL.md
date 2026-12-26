---
name: state-prediction-tk06-h17
description: |
  Skill: Valve Action and Level Change Rules from Trajectory H17
---

### Skill: Valve Action and Level Change Rules from Trajectory H17

**Supported Rules:**
1. **V3 (C-D valve)**: When **C < D (LOW)**, opening V3 increases **B by 1** and decreases **D by 1** (delta: `[0, +1, 0, -1]`).  
   - Observed in step 1: `[4,8,2,3]` → `[4,9,2,2]`.

2. **V1 (A-B valve)**: When **A < B (LOW)**, opening V1 decreases **A by 1** (delta: `[-1, 0, 0, 0]`).  
   - Observed in step 2: `[4,9,2,2]` → `[3,9,2,2]`.

3. **V2 (B-C valve)**: When **B > C (HIGH)**, opening V2 increases **C by 1** and decreases **D by 1** (delta: `[0, 0, +1, -1]`).  
   - Observed in steps 3–5: `[3,9,2,2]` → `[3,9,3,1]` → `[3,9,4,0]` → `[3,9,5,0]`.

**Applicability:**  
These rules apply to the specific comparison cases observed in trajectory H17. The changes are consistent with the valve assignments and the described mechanics (simultaneous updates, zero flooring).

**Unresolved Cases:**  
- Other comparison cases for each valve (e.g., V1 when A = B or A > B, V2 when B = C or B < C, V3 when C = D or C > D) are untested in this trajectory.  
- No evidence rules out alternative change vectors for untested scenarios.  

**Conclusion:**  
The observed steps confirm the rules for V1 (LOW), V2 (HIGH), and V3 (LOW). Future tasks should test remaining comparison cases to refine the valve behavior model.  

**Trajectory Evidence:**  
- H17 steps 1–5 establish the above rules.
