---
name: state-prediction-tk12-h12
description: |
  Skill: Valve Action Effects from Trajectory H12
---

### Skill: Valve Action Effects from Trajectory H12

**Observed Rules:**
- **V2 (B-C Valve):**
  - **HIGH (B > C):** `[+1, -1, 0, -1]` (e.g., Step 1: [7,4,2,8] → [8,3,2,7]).
  - **EQUAL (B = C):** `[0, 0, +1, 0]` (e.g., Step 3: [9,2,2,6] → [9,2,3,6]).
  - **LOW (B < C):** `[0, 0, +1, -1]` (e.g., Step 4: [9,2,3,6] → [9,2,4,5]).
- **V3 (C-D Valve):**
  - **LOW (C < D):** `[+1, +1, -1, 0]` (e.g., Step 5: [9,2,4,5] → [10,3,3,5]).

**Unresolved Cases:**
- **V3 (C-D Valve):** No evidence for **HIGH (C > D)** or **EQUAL (C = D)** cases. These remain untested.

**Applicability:**
- The observed rules apply to the comparison states directly inferred from the trajectory. For example, V2’s HIGH case is confirmed by B=4 > C=2 in Step 1.
- The terminal outcome (reward=0) indicates the goal was not reached despite correct individual steps (e.g., Step 5’s V3 action aligns with the LOW rule).

**Evidence Cited:**
- Trajectory H12, Steps 1–5.
