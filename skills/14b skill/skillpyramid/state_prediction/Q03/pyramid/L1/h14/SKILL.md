---
name: state-prediction-q03-h14
description: |
  Skill for Instance Q03 with reused color inspection logic
---

# State Prediction for Instance Q03

## Purpose
Apply specific permutation rules for key presses based on the branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) determined for the inspected color.

## When to Use
When executing a key press (K1, K2, K3) and the two cards of the inspected color are in the queue, with known branch classification.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice).
- The key pressed (K1, K2, K3), which determines the inspected color (G, R, B).
- The branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the inspected color, determined by [reuse skill: inspect-color-determine-branch-for-permutation | when: key press | provides: branch classification].

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: key press | provides: branch classification]
2. Apply the permutation rule specific to the key and branch:
   - **K1 (G) with BOTH_LEFT**: Swap positions 1 and 5.
   - **K2 (R) with BOTH_RIGHT**: Swap positions 2 and 6.
   - **K3 (B) with BOTH_RIGHT**: Swap positions 2 and 4.
   - **K3 (B) with SPLIT**: Move left B to position 1, right B to position 5, and original position 1 to 6.

## Verification
- Confirm the branch classification matches the positions of the two cards of the inspected color (via reused skill).
- Validate that the permutation rule for the key and branch is applied correctly to produce the next state.

## Constraints / Guardrails
- Permutation rules are only applied when the branch is known and valid (BOTH_LEFT, SPLIT, BOTH_RIGHT).
- No evidence exists for **K1** or **K2** when the inspected color cards are split or both in the right/left (other than the tested cases). These remain untested possibilities.
- This skill assumes the branch classification is accurate and complete, as determined by the reused skill.

## Output
- The transformed queue state after applying the permutation rule for the selected key and branch.
