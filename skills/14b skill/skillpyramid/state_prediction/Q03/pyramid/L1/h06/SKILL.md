---
name: state-prediction-q03-h06
description: |
  Skill: Q03 Key Press Rearrangement Rules (with shared inspection logic)
---

# Q03 Key Press Rearrangement Rules

## Purpose
Apply key-specific permutation rules to the queue state after determining the branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) for the inspected color.

## When to Use
After pressing a key (K1, K2, K3) and determining the branch for its assigned color via [reuse skill: inspect-color-determine-branch-for-permutation | when: key pressed and color cards in queue | provides: branch (BOTH_LEFT/SPLIT/BOTH_RIGHT)].

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice).
- The key pressed (K1, K2, K3), which determines the inspected color (G, R, B).
- The branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) determined by the shared inspection skill.

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: key pressed and color cards in queue | provides: branch (BOTH_LEFT/SPLIT/BOTH_RIGHT)].
2. Based on the key and the determined branch, apply the corresponding permutation rule:
   - **K1 (G):**
     - **BOTH_LEFT**: New state is `[5,1,2,3,4,6]`.
     - **SPLIT**: New state is `[3,2,1,4,5,6]`.
   - **K2 (R):**
     - **SPLIT**: New state is `[3,1,2,4,5,6]`.
     - **BOTH_LEFT**: New state is `[6,1,2,3,4,5]`.
   - **K3 (B):**
     - **SPLIT**: New state is `[2,3,4,5,6,1]`.
     - **BOTH_RIGHT**: New state is `[1,4,2,3,5,6]`.

## Verification
- Confirm the branch was correctly determined by the shared inspection skill.
- Validate the new queue state matches the expected permutation for the key and branch.

## Constraints / Guardrails
- Unresolved cases (e.g., missing branch rules for a key) require further testing.
- This skill assumes the branch is already determined by the shared inspection logic.

## Output
- The new queue state after applying the key-specific permutation rule for the determined branch.
