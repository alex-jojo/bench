---
name: state-prediction-q03-h19
description: |
  Skill for Instance Q03 with reused color inspection logic
---

# State Prediction for Instance Q03

## Purpose
Apply key-specific permutations to the queue based on observed color positions and branch classification.

## When to Use
When executing key presses (K1, K2, K3) in Instance Q03, after determining the branch for the key's assigned color.

## Inputs / Expected Context
- Current queue state (six distinct cards with colors R, B, G, each appearing twice)
- Key pressed (K1, K2, K3) which determines the inspected color (G, R, B)
- Branch classification (BOTH_LEFT/SPLIT/BOTH_RIGHT) from [reuse skill: inspect-color-determine-branch-for-permutation | when: before applying permutation | provides: branch (BOTH_LEFT/SPLIT/BOTH_RIGHT)]

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: before applying permutation | provides: branch (BOTH_LEFT/SPLIT/BOTH_RIGHT)]
2. Apply key-specific permutation rules based on the determined branch:
   - **K1 (G) - SPLIT**: Reverse positions 1–3 (e.g., [B24, R39, G59, ...] → [G59, R39, B24, ...])
   - **K3 (B) - SPLIT**: Move left blue to position 2 and right blue to position 4 (e.g., [G59, R39, B24, R81, B38, G44] → [R39, B24, R81, B38, G44, G59])
   - **K3 (B) - BOTH_LEFT**: Swap blue cards with green cards in positions 3 and 5 (e.g., [B24, R81, B38, G44, G59, R39] → [B24, R81, G59, G44, B38, R39])

## Verification
- Confirm the branch classification matches the queue state using the reused inspection skill
- Validate that the permutation matches the documented behavior for the key-branch combination

## Constraints / Guardrails
- Only applies to tested key-branch combinations (K1-SPLIT, K3-SPLIT, K3-BOTH_LEFT)
- Does not handle unobserved branches (K1-BOTH_LEFT, K1-BOTH_RIGHT, K3-BOTH_RIGHT)
- Assumes the reused inspection skill has correctly identified the branch

## Output
- Modified queue state after applying the key-specific permutation for the determined branch
