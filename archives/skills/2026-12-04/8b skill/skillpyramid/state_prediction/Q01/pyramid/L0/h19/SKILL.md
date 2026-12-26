---
name: state-prediction-q01-h19
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**
  - **BOTH_RIGHT:** When both red cards are in positions 4–6, pressing K1 moves the left red card (position 4) to position 5, leaving the right red card (position 6) unchanged (observed in step 1).
  - **SPLIT:** When red cards are split (one in 1–3, one in 4–6), pressing K1 moves the right red card (position 4) to the front (position 1), leaving the left red card (position 3) unchanged (observed in step 5).
  - **BOTH_LEFT:** Not tested in this trajectory.

- **K2 (Blue):**
  - **BOTH_LEFT:** When both blue cards are in positions 1–3, pressing K2 moves the right blue card (position 3) to the end (position 6), leaving the left blue card (position 2) unchanged (observed in step 3).
  - **SPLIT:** When blue cards are split (one in 1–3, one in 4–6), pressing K2 swaps their positions (observed in step 6).
  - **BOTH_RIGHT:** Not tested in this trajectory.

- **K3 (Green):**
  - **BOTH_LEFT:** When both green cards are in positions 1–3, pressing K3 swaps their positions, moving the left green card (position 1) to the end (position 6) and the right green card (position 2) to the front (position 1) (observed in step 2).
  - **SPLIT:** When green cards are split (one in 1–3, one in 4–6), pressing K3 swaps their positions (observed in step 4).
  - **BOTH_RIGHT:** Not tested in this trajectory.

**Unresolved Cases:**
- The rules for **BOTH_LEFT** and **BOTH_RIGHT** for all keys are not fully tested in this trajectory. For example, K1’s **BOTH_LEFT** and K2’s **BOTH_RIGHT** scenarios are unexplored. These could involve different rearrangement patterns (e.g., swapping, moving to specific positions) that are not confirmed here.

**Evidence-Based Exclusions:**
- No evidence contradicts the observed rules. All steps in the trajectory align with the derived rules for the tested cases.

**Applicability:**
- These rules apply to the specific instances in the trajectory (H19). Other scenarios may require further testing.
