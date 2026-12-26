---
name: state-prediction-tk09-h07
description: |
  Skill: Valve Action Rules from Trajectory H07
---

### Skill: Valve Action Rules from Trajectory H07

**Observed Rules:**  
1. **V3 (C-D EQUAL):** When C and D are equal, opening V3 decreases A and B by 1, increases C by 1, and leaves D unchanged.  
   - *Evidence:* Step 1 ([4,4,6,6] → [3,3,7,6]) and Step 3 ([3,3,7,7] → [2,2,8,7]).  

2. **V2 (B-C LOW):** When B is lower than C, opening V2 increases D by 1.  
   - *Evidence:* Steps 2 ([3,3,7,6] → [3,3,7,7]), 4 ([2,2,8,7] → [2,2,8,8]), and 5 ([2,2,8,8] → [2,2,8,9]).  

3. **V1 (A-B EQUAL):** When A and B are equal, opening V1 decreases C by 1.  
   - *Evidence:* Step 6 ([2,2,8,9] → [2,2,7,9]).  

**Unresolved Cases:**  
- Other comparison cases (e.g., V2 when B > C, V1 when A ≠ B, V3 when C ≠ D) are untested in this trajectory.  

**Applicability:**  
These rules apply to the observed conditions in H07. Unspecified scenarios require further testing.
