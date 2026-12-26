---
name: state-prediction-q03-h16
description: |
  Skill for Instance Q03 with reused color inspection and branch determination
---

# State Prediction for Instance Q03

## Purpose
Apply key-specific permutation rules to the queue state based on inspected color positions and branch classification.

## When to Use
When executing a key press (K1, K2, or K3) in Instance Q03, after determining the branch for the inspected color.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice)
- The key pressed (K1, K2, K3), which determines the inspected color (G, R, B)
- The branch classification (BOTH_LEFT/SPLIT/BOTH_RIGHT) for the inspected color

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: key pressed | provides: branch (BOTH_LEFT/SPLIT/BOTH_RIGHT)]
2. For K1 (G):
   - If branch is BOTH_RIGHT: Apply permutation [1, 3, 4, 5, 6, 2]
   - If branch is SPLIT: Apply permutation [3, 2, 1, 4, 5, 6]
3. For K2 (R):
   - If branch is SPLIT: Apply permutation [3, 1, 2, 4, 5, 6]
4. For K3 (B):
   - If branch is SPLIT: Apply permutation [2, 3, 4, 5, 6, 1]
   - If branch is BOTH_RIGHT: Apply permutation [1, 4, 3, 2, 5, 6]

## Verification
- Confirm the branch classification matches the positions of the two inspected color cards via the reused skill
- Verify the permutation application matches the rule for the key and branch
- Ensure the queue state is updated correctly according to the permutation

## Constraints / Guardrails
- Only applies tested permutation rules for K1 (BOTH_RIGHT/SPLIT), K2 (SPLIT), and K3 (SPLIT/BOTH_RIGHT)
- Unresolved cases (e.g., K1/BOTH_LEFT, K2/BOTH_LEFT, etc.) remain untested and unsupported
- Does not handle cases where both cards of the inspected color are not present in the queue

## Output
- Updated queue state after applying the key-specific permutation for the determined branch
