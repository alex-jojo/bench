---
name: state-prediction-q10-h04
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

```markdown
### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**
- **K1 (G):** When both G cards are in the **right half (positions 4-6)**, one is moved to the **left half (positions 1-3)**, and the other remains in the right. If split, no change.
- **K2 (B):** When both B cards are in the **left half (positions 1-3)**, one is moved to the **right half (positions 4-6)**, and the other remains in the left. If split, no change.
- **K3 (R):** When R cards are **split (one in each half)**, they are **swapped with each other**.

**Applicability:**
- **K1** (G): Applies to cases where both G cards are in the right half (e.g., initial state in trajectory H04).
- **K2** (B): Applies to cases where both B cards are in the left half (e.g., initial state in trajectory H04).
- **K3** (R): Applies to cases where R cards are split (e.g., steps 3, 4, 5 in trajectory H04).

**Unresolved Cases:**
- **K1** and **K2**: When split, the rules do not consistently apply (e.g., K1 in trajectory H04 step 2 shows no change, while K2 in step 5 also shows no change).
- **K3**: When both R cards are in the same half (not observed in H04), the rule is not tested.

**Evidence from Trajectory H04:**
- **K1 (G)**: Moves G cards from right to left when both are in the right (step 1).
- **K2 (B)**: Moves B cards from left to right when both are in the left (step 1).
- **K3 (R)**: Swaps split R cards (steps 3, 4, 5).

**Terminal Reward:** 0 (goal not reached within budget).
```
