---
name: state-prediction-q04-h06
description: |
  Skill: Green Card Positioning via Split and Both-Right States
---

## Skill: Green Card Positioning via Split and Both-Right States

**Rules:**
- **K2 (Green)**: 
  - **SPLIT** (one card in each half): [reuse skill: split-case-right-to-left | when: SPLIT | provides: move right card to left half]
  - **BOTH_RIGHT** (both in positions 4–6): Move both Green cards to the **left half**.

**Applicability:**
- Valid for the recorded trajectory (H06) where Green cards transitioned from split to both-right and then to the goal positions (1 and 5). 
- The observed effect aligns with moving Green cards to the left when both are in the right and to the right when split.

**Unresolved Cases:**
- **BOTH_LEFT** for Green: Not tested in this instance. The trajectory does not include a scenario where both Green cards are in the left half.
- **K1 (Red)** and **K3 (Blue)** effects: Not fully characterized due to limited data in the trajectory.

**Evidence:**
- Trajectory H06: Pressing K2 when Green cards were split (positions 3 and 5) moved them to positions 5 and 6 (right). Subsequent pressing when both were in the right (positions 5 and 6) moved them to positions 1 and 5 (goal state).
