---
name: state-prediction-q06-h09
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**

- **K1 (Green):**
  - **BOTH_RIGHT**: Rotate the first three positions right once (e.g., positions 1→2→3→1).
  - **SPLIT**: Swap positions 4 and 6.

- **K2 (Blue):**
  - **SPLIT**: Rotate the entire queue left once (e.g., positions 1→2→3→4→5→6→1).

- **K3 (Red):**
  - **BOTH_LEFT**: Swap positions 1 and 5.

**Applicability:**
- These rules apply based on the positions of the two cards of the inspected color (from `inspection_colors`) before each key press.
- Branches are determined by whether the two cards are in the left half (1–3), right half (4–6), or split between halves.

**Unresolved Cases:**
- **K1 (Green)**: No evidence for **BOTH_LEFT** (both green cards in 1–3) or **BOTH_RIGHT** with different card positions.
- **K2 (Blue)**: No evidence for **BOTH_LEFT** or **BOTH_RIGHT** (both blue cards in same half).
- **K3 (Red)**: No evidence for **SPLIT** (one red card in left, one in right).

**Evidence from Trajectory H09:**
- K1 (BOTH_RIGHT): Step 2 ([B4, R96, R47, G23, G31, B85] → [R47, B4, R96, G23, G31, B85]).
- K1 (SPLIT): Step 4 ([B4, R96, G23, G31, B85, R47] → [B4, R96, G23, R47, B85, G31]).
- K2 (SPLIT): Step 3 ([R47, B4, R96, G23, G31, B85] → [B4, R96, G23, G31, B85, R47]) and Step 5 ([B4, R96, G23, R47, B85, G31] → [R96, G23, R47, B85, G31, B4]).
- K3 (BOTH_LEFT): Step 1 ([G31, R96, R47, G23, B4, B85] → [B4, R96, R47, G23, G31, B85]) and Step 7 ([R96, G23, R47, B4, G31, B85] → [G31, G23, R47, B4, R96, B85]).

**Note:** Unresolved cases remain untested and may require further observations.
