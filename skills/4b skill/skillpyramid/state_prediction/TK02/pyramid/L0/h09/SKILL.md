---
name: state-prediction-tk02-h09
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the trajectory, the rules for valve effects are inferred as follows:

- **V1 (A & B):**
  - **EQUAL** (A = B): Delta `[1, 0, 0, -1]` (A↑1, D↓1).
  - **HIGH** (A > B): Delta `[-1, 0, -1, +1]` (A↓1, C↓1, D↑1).
  - **LOW** (A < B): Delta `[1, 0, 0, 0]` (A↑1).

- **V2 (B & C):**
  - **LOW** (B < C): Delta `[-1, +1, 0, +1]` (A↓1, B↑1, D↑1).

- **V3 (C & D):**
  - **HIGH** (C > D): Delta `[0, 0, +1, 0]` (C↑1).

**Unresolved Cases:**
- **V2** (HIGH or EQUAL) and **V3** (EQUAL or LOW) are not tested in the trajectory. These cases cannot be determined from the provided data, so their rules remain unverified. 

**Supported Rules:**
- The rules for V1 (EQUAL, HIGH, LOW), V2 (LOW), and V3 (HIGH) are supported by the trajectory. Other cases require further evidence. 

**Note:** The delta vectors are applied to all four tanks simultaneously, even though valves are assigned to two tanks. This is consistent with the observed changes in the trajectory.
