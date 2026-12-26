---
name: state-prediction-q02-h16
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**
- **K1 (B)**: When the two B cards are **SPLIT** (one in positions 1–3, one in 4–6), the rearrangement is `[4, 1, 2, 3, 5, 6]` (moves the left B to position 1, swaps the first three cards, and leaves the right B in position 6). Observed in steps 3 and 6 of trajectory **H16**.
- **K2 (G)**: When the two G cards are **BOTH_LEFT** (positions 1–3), the rearrangement is `[1, 3, 4, 5, 6, 2]` (swaps the two G cards and moves the second to the end). Observed in step 1 of **H16**.
- **K3 (R)**: 
  - **SPLIT** (one R in 1–3, one in 4–6): Rearrangement is `[1, 2, 3, 5, 6, 4]` (moves the right R to position 6). Observed in steps 2 and 5 of **H16**.
  - **BOTH_RIGHT** (both R in 4–6): Rearrangement is `[4, 2, 3, 1, 5, 6]` (moves the first R in the right half to position 1). Observed in step 4 of **H16**.

**Unresolved Cases:**
- **K1 (B)**: No observed cases for **BOTH_LEFT** or **BOTH_RIGHT** branches. These remain untested.
- **K2 (G)**: Only **BOTH_LEFT** is observed; **SPLIT** and **BOTH_RIGHT** are untested.
- **K3 (R)**: No other branches or additional examples to confirm consistency beyond **SPLIT** and **BOTH_RIGHT**.

**Trajectory Evidence:**
- **H16** confirms the rules for K1 (SPLIT), K2 (BOTH_LEFT), and K3 (SPLIT and BOTH_RIGHT). The terminal reward of 1 validates the rules led to the goal.
