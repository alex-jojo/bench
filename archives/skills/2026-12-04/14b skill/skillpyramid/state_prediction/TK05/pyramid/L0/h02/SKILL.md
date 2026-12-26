---
name: state-prediction-tk05-h02
description: |
  Skill: Valve Action Effects from Trajectory H02
---

### Skill: Valve Action Effects from Trajectory H02

**Observed Rules:**
1. **V3 (C-D Valve):**
   - **LOW (C < D):** C increases by 1, D increases by 1 (e.g., step 1: [2,4] → [3,5]).
   - **EQUAL (C = D):** D increases by 1 (e.g., step 3: [4,4] → [4,5]).
   - **HIGH (C > D):** D decreases by 1, B decreases by 1 (e.g., step 6: [6,5] → [6,4] with B=3→2).

2. **V2 (B-C Valve):**
   - **EQUAL (B = C):** A decreases by 1, C increases by 1, D decreases by 1 (e.g., step 2: [3,3] → [3,4] with A=6→5, D=5→4).
   - **LOW (B < C):** A increases by 1, C increases by 1 (e.g., steps 4 and 5: [3,4] → [3,5] with A=5→6, A=6→7).

**Applicability:**  
These rules apply to the specific comparison states observed in trajectory H02. For example, V3's HIGH case (C > D) caused D and B to decrease, while V2's LOW case (B < C) caused A and C to increase. 

**Unresolved Cases:**  
- V3's behavior when D is LOW (C > D) is not tested in other scenarios (e.g., C=5, D=3).
- V2's behavior when B > C (HIGH) is untested.
- No evidence for V1's effects, as it was never opened in this trajectory.

**Evidence:**  
Trajectory H02 confirms the above rules for the tested conditions. Other possibilities remain untested and cannot be ruled out.
