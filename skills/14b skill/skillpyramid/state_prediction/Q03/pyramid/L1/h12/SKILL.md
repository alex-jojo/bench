---
name: state-prediction-q03-h12
description: |
  Skill for Instance Q03 with delegated color inspection and branch determination
---

# State Prediction for Instance Q03

## Purpose
Apply specific permutation rules for key presses based on the branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) determined by the inspected color.

## When to Use
When executing a key press (K1, K2, K3) in the Q03 instance, after determining the branch for the key's assigned color.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice).
- The key pressed (K1, K2, K3), which determines the inspected color (G, R, B).
- The branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) for the inspected color, determined by [reuse skill: inspect-color-determine-branch-for-permutation | when: before permutation | provides: branch classification].

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: before permutation | provides: branch classification]
2. Apply the following rules based on the key and branch:
   - **K1 (G):** When branch is **SPLIT**, swap positions **1 ↔ 3**.
   - **K2 (R):** When branch is **SPLIT**, swap positions **1 ↔ 3**.
   - **K3 (B):** When branch is **BOTH_RIGHT**, swap positions **2 ↔ 4**.
3. Execute the permutation on the queue state.

## Verification
- Confirm the branch classification matches the positions of the two cards of the inspected color.
- Ensure the permutation is applied correctly based on the key and branch.

## Constraints / Guardrails
- Rules for K1/BOTH_LEFT, K1/BOTH_RIGHT, K3/SPLIT, and K3/BOTH_LEFT are untested and remain unknown.
- This skill assumes the branch classification is provided by [reuse skill: inspect-color-determine-branch-for-permutation].

## Output
- The updated queue state after applying the permutation rule for the key and branch.
