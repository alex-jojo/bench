---
name: state-prediction-tk01-h06
description: |
  Skill: Valve Delta Rules from Trajectory H06
---

### Skill: Valve Delta Rules from Trajectory H06

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL**: Delta `[0, +1, 0, 0]` (B increases by 1).
  - **LOW** (A < B): Delta `[-1, +1, 0, 0]` (A decreases by 1, B increases by 1).
- **V2 (B-C):**
  - **EQUAL**: Delta `[0, 0, +1, 0]` (C increases by 1).
- **V3 (C-D):**
  - **EQUAL**: Delta `[0, 0, 0, +1]` (D increases by 1).
  - **LOW** (C < D): Delta `[0, 0, -1, +1]` (C decreases by 1, D increases by 1).

**Unresolved Cases:**
- **HIGH** comparisons for all valves (e.g., A > B for V1, B > C for V2, C > D for V3) are **not tested** in this trajectory. The rules for these cases remain **undetermined**.

**Observations:**
- The trajectory uses 6 steps to reach the goal, with all changes applied simultaneously. For example, opening **V2** when B and C are equal increases C by 1 (step 1), and opening **V3** when C and D are equal increases D by 1 (step 2). 
- The **HIGH** cases are not observed, so their delta vectors cannot be inferred from this data. 

**Note:** This skill applies only to the tested cases. Unresolved HIGH cases may require additional trajectories for validation.
