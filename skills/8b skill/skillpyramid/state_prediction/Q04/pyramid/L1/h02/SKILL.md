---
name: state-prediction-q04-h02
description: |
  Skill: Rearrangement Rules for Keys Based on Trajectory H02 with Reuse
---

### Skill: Rearrangement Rules for Keys Based on Trajectory H02

**Applicable Rules:**

- **K1 (Red, R):**
  - **BOTH_LEFT**: When both R cards are in positions 1–3, pressing K1 moves them to positions 2 and 4.
  - **SPLIT**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for R | provides: move right R to position 4]

- **K2 (Green, G):**
  - **BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K2 moves them to positions 1 and 5.

- **K3 (Blue, B):**
  - **SPLIT**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for B | provides: move right B to position 4]

**Unresolved Cases:**
- **K1 (R) BOTH_RIGHT**: No evidence exists for how K1 behaves when both R cards are in the right half (positions 4–6).
- **K2 (G) BOTH_LEFT or SPLIT**: No steps in the trajectory involve G cards in the left half or split scenarios for K2.
- **K3 (B) BOTH_LEFT or BOTH_RIGHT**: No steps in the trajectory involve B cards in the left half or both in the right half.

**Observations:**
- The rules are derived from the trajectory H02, where the goal was achieved within the budget (reward = 1). The steps confirm the rearrangement logic for the specified cases.
- The rules are consistent with the observed transitions, but alternative explanations (e.g., different rearrangement patterns) remain possible for untested cases.
