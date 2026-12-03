---
name: state-prediction-tk12-h09
description: |
  Skill: Valve Action Rules from Trajectory H09 with shared tank adjustment
---

## Skill: Valve Action Rules from Trajectory H09

### Supported Rules
1. **V1 (A & B) - HIGH (A > B):**  
   [reuse skill: adjust-left-tank-by-comparison | when: V1 is opened and A > B | provides: adjust left tank (A) by -1]  
   - **Applicability:** Observed in steps 2 and 3 (e.g., [8,3,6,9] → [7,3,7,8]).  
   - **Evidence:** Directly derived from the trajectory's steps where A > B.

2. **V2 (B & C) - LOW (B < C):**  
   [reuse skill: adjust-left-tank-by-comparison | when: V2 is opened and B < C | provides: adjust left tank (B) by +1]  
   - **Applicability:** Observed in steps 1, 5, 6, 7, and 8 (e.g., [8,3,5,10] → [8,3,6,9]).  
   - **Evidence:** Consistent across multiple steps where B < C.

3. **V3 (C & D) - HIGH (C > D):**  
   [reuse skill: adjust-left-tank-by-comparison | when: V3 is opened and C > D | provides: adjust left tank (C) by -1]  
   - **Applicability:** Observed in step 4 (e.g., [6,3,8,7] → [6,4,7,7]).  
   - **Evidence:** Directly derived from the single instance where C > D.

### Unresolved Cases
- **V1 (A & B) - EQUAL (A = B):**  
  - **Possibility:** No data exists in the trajectory to determine the change.  
- **V2 (B & C) - EQUAL (B = C) or HIGH (B > C):**  
  - **Possibility:** No data exists in the trajectory to determine the change.  
- **V3 (C & D) - EQUAL (C = D) or LOW (C < D):**  
  - **Possibility:** No data exists in the trajectory to determine the change.  

### Notes
- All changes occur simultaneously, and tank levels are clamped to zero if negative.  
- The trajectory's success (reward = 1) confirms the rules are sufficient for this instance.  
- Other scenarios (e.g., V2's HIGH case) require additional data to validate.
