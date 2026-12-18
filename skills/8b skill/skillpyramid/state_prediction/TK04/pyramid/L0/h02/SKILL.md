---
name: state-prediction-tk04-h02
description: |
  Skill: Valve Rule Inference from Trajectory Observations
---

### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A & B):**
  - **LOW (A < B):** Delta = [0, +1, 0, 0] (tested in step 1: A=5→5, B=6→7).
  - **EQUAL (A = B):** Delta = [-1, 0, 0, 0] (tested in steps 3 and 5: A=6→5, B=6→6; A=5→4, B=5→5).
- **V2 (B & C):**
  - **HIGH (B > C):** Delta = [0, -1, +1, 0] (tested in step 2: B=7→6, C=2→3).
  - **EQUAL (B = C):** Delta = [0, +1, +1, 0] (tested in step 6: B=5→6, C=5→6).
- **V3 (C & D):**
  - **HIGH (C > D):** Delta = [0, 0, 0, +1] (tested in step 4: D=2→3).

**Unresolved Cases:**
- **V1 (A > B):** No observed examples; rules for HIGH comparison are untested.
- **V2 (B < C):** No observed examples; rules for LOW comparison are untested.
- **V3 (C = D or C < D):** No observed examples; rules for EQUAL or LOW comparisons are untested.

**Key Observations:**
- The delta vector applies **only to the two tanks connected to the valve**, with other tanks unchanged (e.g., V1's delta affects A and B only).
- The trajectory confirms that **each valve's behavior is deterministic** based on the comparison case, but not all cases are covered in the provided data.
- The reward (1) indicates the sequence reached the goal, but individual steps may still have untested rules (e.g., V1 in HIGH case).

**Limitations:**  
This skill cannot generalize to untested scenarios (e.g., V1 in HIGH). Future tasks must verify these cases independently.
