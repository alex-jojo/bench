---
name: state-prediction-q02-h08
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Observed Rules:**

- **K1 (Blue):**
  - **BOTH_LEFT**: Swap positions 2 ↔ 5 (observed in step 5 of H08).
  - **SPLIT**: Swap positions 1 ↔ 4 and 2 ↔ 3 (observed in steps 3, 4, and 6 of H08).

- **K2 (Green):**
  - **SPLIT**: Swap positions 3 ↔ 6 (observed in step 1 of H08).

- **K3 (Red):**
  - **BOTH_RIGHT**: Swap positions 1 ↔ 4 (observed in step 2 of H08).

**Applicability:**
- These rules apply to the observed branch conditions (BOTH_LEFT, SPLIT, BOTH_RIGHT) for each key based on the trajectory H08. The rules are derived from transitions where the key press directly altered the queue structure.

**Unresolved Cases:**
- **K2** has no observed data for **BOTH_LEFT** or **BOTH_RIGHT** branches.
- **K3** has no observed data for **SPLIT** or **BOTH_LEFT** branches.
- **K1**'s **BOTH_RIGHT** branch is untested (no instance where blue cards are both in positions 4–6).

**Caveats:**
- Single examples (e.g., K2’s SPLIT rule) do not confirm universal behavior; further testing is needed for unobserved branches.
- The trajectory H08 failed to reach the goal, but individual steps align with the derived rules.
