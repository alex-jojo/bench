---
name: state-prediction-q03-h11
description: |
  Apply key-specific permutation rules after inspecting color and determining branch via [reuse skill: inspect-color-determine-branch-for-permutation | when: key press | provides: branch classification]
---

# State Prediction for Queue Permutations (H11)

## Purpose
Execute specific card permutations based on key press (K1/K2/K3), color inspection, and branch classification (BOTH_LEFT/SPLIT/BOTH_RIGHT) derived from the queue state.

## When to Use
After a key press (K1, K2, or K3) when the queue contains six distinct cards with two of each color (R, B, G).

## Inputs / Expected Context
- Current queue state (six distinct cards with colors R, B, G, each appearing twice)
- Key pressed (K1, K2, K3) which determines the inspected color (G, R, B)

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: key press | provides: branch classification]
2. **Apply key-specific permutation rules** based on the determined branch:
   - **K1 (G):** 
     - If branch is SPLIT, swap positions 1 and 3 (observed in H11 steps 1 and 3)
   - **K3 (B):** 
     - If branch is BOTH_RIGHT, swap positions 2 and 4 (observed in H11 step 2)
     - If branch is SPLIT, rotate the entire queue left by one (observed once in H11 step 6)
   - **K2 (R):** 
     - If branch is SPLIT, swap positions 1 and 3 (observed in H11 step 5)
     - **BOTH_LEFT** case (both R cards in positions 1-3) is untested beyond H11 step 4, where position 6 moved to position 1 (not confirmed as a general rule)

## Verification
- Confirm the branch classification matches the queue state via the reused skill
- Validate that the applied permutation aligns with the key-specific rules and observed behavior

## Constraints / Guardrails
- K2's BOTH_LEFT behavior is untested beyond one example
- K3's SPLIT rotation is based on a single observation
- Permutation rules are derived from limited observations and may not cover all edge cases

## Output
- Modified queue state after applying the key-specific permutation rule
