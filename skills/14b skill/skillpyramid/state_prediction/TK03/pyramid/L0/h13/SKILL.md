---
name: state-prediction-tk03-h13
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V3 (C-D) EQUAL**:  
   - When C and D are equal, opening V3 decreases A and C by 1, leaves B and D unchanged.  
   - *Evidence*: Trajectory H13 steps 1 and 3 (`[7,3,7,7]` → `[6,3,6,7]` and `[5,4,7,7]` → `[4,4,6,7]`).

2. **V3 (C-D) LOW**:  
   - When C < D, opening V3 decreases A by 1, increases B and C by 1, leaves D unchanged.  
   - *Evidence*: Trajectory H13 step 2 (`[6,3,6,7]` → `[5,4,7,7]`).

3. **V1 (A-B) EQUAL**:  
   - When A and B are equal, opening V1 increases A by 1, decreases B and C by 1, leaves D unchanged.  
   - *Evidence*: Trajectory H13 step 4 (`[4,4,6,7]` → `[5,3,5,7]`).

4. **V1 (A-B) HIGH**:  
   - When A > B, opening V1 increases A by 1, leaves B, C, D unchanged.  
   - *Evidence*: Trajectory H13 step 6 (`[4,2,6,7]` → `[5,2,6,7]`).

5. **V2 (B-C) LOW**:  
   - When B < C, opening V2 decreases A and B by 1, increases C by 1, leaves D unchanged.  
   - *Evidence*: Trajectory H13 step 5 (`[5,3,5,7]` → `[4,2,6,7]`).

**Unresolved Cases:**  
- V1 (A-B) LOW (A < B) and V3 (C-D) HIGH (C > D) are untested in this trajectory.  
- No evidence rules out alternative change vectors for these cases.  

**Applicability:**  
These rules apply to the observed comparison cases in H13. Other scenarios require further testing.
