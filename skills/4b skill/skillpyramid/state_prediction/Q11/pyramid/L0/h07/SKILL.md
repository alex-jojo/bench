---
name: state-prediction-q11-h07
description: |
  Skill: Key Rearrangement Rules for SPLIT Branch
---

```markdown
# Skill: Key Rearrangement Rules for SPLIT Branch

**Supported Rules:**
- **K1 (Red):** When two Red cards are split (one in first half, one in second), the first card (in first half) moves to position 3, and the second card (in second half) remains in position 6.
- **K2 (Green):** When two Green cards are split, the first card (in first half) moves to position 3, and the second card (in second half) moves to position 5.
- **K3 (Blue):** When two Blue cards are split, the first card (in first half) moves to position 2, and the second card (in second half) moves to position 5.

**Applicability:**
- These rules apply exclusively to the **SPLIT** branch, as observed in the provided trajectories (H07).
- The rules are derived from the specific movements of cards during key presses when the two inspected cards are split.

**Unresolved Cases:**
- **BOTH_LEFT** and **BOTH_RIGHT** branches (cards in same half) are not tested in the given trajectories. No evidence is available to determine their rearrangement rules.
- The exact behavior of keys when cards are in **BOTH_LEFT** or **BOTH_RIGHT** remains unconfirmed and requires further experimentation.

**Evidence:**
- Trajectory H07 confirms the SPLIT rules for K1, K2, and K3 through four steps, showing consistent card movements when split.
- No terminal reward is achieved (reward=0), indicating the goal state was not reached within the budget, but individual steps were valid.

**Untested Possibilities:**
- The rules for **BOTH_LEFT** and **BOTH_RIGHT** branches are not validated by the provided data. Alternative explanations (e.g., swapping, shifting, or other rearrangements) are possible but unconfirmed.
```
