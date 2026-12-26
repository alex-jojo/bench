---
name: state-prediction-tk03-h18
description: |
  **Skill: Valve V1 and V2 behavior observed in trajectory H18**
---

**Skill: Valve V1 and V2 behavior observed in trajectory H18**

- **V1 Rules**:
  - **EQUAL (A = B)**: Opens with delta [**+1, -1, 0, 0**]. Observed in H18 step 1 (before: [2,2,8,5] → after: [3,1,7,5]).
  - **HIGH (A > B)**: Opens with delta [**+1, 0, 0, 0**]. Observed in H18 steps 3, 5, 6 (e.g., [2,0,8,5] → [3,0,8,5]).

- **V2 Rules**:
  - **LOW (B < C)**: Opens with delta [**-1, -1, +1, 0**]. Observed in H18 steps 2 and 4 (e.g., [3,1,7,5] → [2,0,8,5]; clamping applies to B in step 4).

- **Unresolved Cases**:
  - V1's **LOW (B > A)** and V2's **HIGH (B > C)**, **EQUAL (B = C)** cases are untested in this trajectory.
  - V3 behavior is not observed here.

- **Context**: The observed rules align with the steps in H18, but untested scenarios (e.g., V2's HIGH case) remain possible. The trajectory’s failure to reach the goal [2,0,10,5] suggests further exploration of V2’s impact on C (e.g., repeated LOW case applications) might be needed.
