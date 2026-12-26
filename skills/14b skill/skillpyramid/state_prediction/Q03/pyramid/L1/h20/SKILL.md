---
name: state-prediction-q03-h20
description: |
  Skill for Instance Q03 with reused color inspection logic
---

# State Prediction for Instance Q03

## Purpose
Apply key-specific permutation rules to the queue based on the inspected color's branch classification.

## When to Use
When executing a key press (K1, K2, K3) in Instance Q03, after determining the branch for the inspected color.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice).
- The key pressed (K1, K2, K3), which determines the inspected color (G, R, B).

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: before key press | provides: branch classification]
2. **Apply permutation rules** based on the key and branch:
   - **K3 (Blue)**:
     - **BOTH_RIGHT**: Swap positions 2 and 4.
     - **SPLIT**: Rotate the entire queue left by one (positions [2,3,4,5,6,1]).
   - **K2 (Red)**:
     - **BOTH_LEFT**: Swap positions 1 and 6.
     - **SPLIT**: Swap positions 1 and 3 (observed in trajectory H20, step 5).
   - **K1 (Green)**:
     - **BOTH_RIGHT**: Swap positions 2 and 6.

## Verification
- Confirm the branch classification matches the positions of the two cards of the inspected color.
- Validate that the permutation rule for the key and branch produces the expected queue state.

## Constraints / Guardrails
- The exact rule for **K2 (Red)** in the **SPLIT** branch may require further testing, as the observed effect in step 5 (H20) involves more than a simple swap of positions 1 and 3. Alternative explanations (e.g., complex permutations) remain possible but are not ruled out by the current data.

## Output
- The transformed queue state after applying the key-specific permutation rule for the determined branch.
