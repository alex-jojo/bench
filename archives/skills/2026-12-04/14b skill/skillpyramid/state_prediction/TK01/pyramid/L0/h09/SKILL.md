---
name: state-prediction-tk01-h09
description: |
  Skill: Valve Action Rules Based on Trajectory H09
---

### Skill: Valve Action Rules Based on Trajectory H09

**Observed Rules:**
- **V1 (A-B):**
  - **EQUAL**: B increases by 1 (e.g., step 2: [7,7] → [7,8]).
  - **LOW (A < B)**: A decreases by 1, B increases by 1 (e.g., step 3: [7,8] → [6,9]).
- **V2 (B-C):**
  - **HIGH (B > C)**: B increases by 1, C unchanged (e.g., steps 4 and 6: [9,4] → [10,4]; [10,3] → [11,3]).
- **V3 (C-D):**
  - **EQUAL**: D increases by 1 (e.g., step 1: [5,5] → [5,6]).
  - **LOW (C < D)**: C decreases by 1, D increases by 1 (e.g., step 5: [5,6] → [4,7]).

**Unresolved Cases:**
- **V2 (B-C):** No observations for EQUAL or LOW comparisons. These remain untested.
- **V1 (A-B):** No observations for HIGH (A > B) comparisons.
- **V3 (C-D):** No observations for HIGH (C > D) comparisons.

**Applicability:**
These rules apply to the specific comparisons and valves observed in trajectory H09. Untested scenarios (e.g., V2 in EQUAL/LOW, V1/V3 in HIGH) are not ruled out and require further validation. The current rules may not suffice to achieve the goal in this instance.
