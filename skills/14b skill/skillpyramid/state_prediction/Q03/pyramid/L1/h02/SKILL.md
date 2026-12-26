---
name: state-prediction-q03-h02
description: |
  Provisional Skill for Instance Q03 with color inspection delegation
---

# Provisional Skill for Instance Q03

## Purpose
Apply key-specific permutation rules to the queue state based on the branch determined by the inspected color.

## When to Use
When executing a key press (K1/K2/K3) and needing to apply the corresponding permutation rule based on the branch of the inspected color.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice)
- The key pressed (K1, K2, K3)

## Workflow
[reuse skill: inspect-color-determine-branch-for-permutation | when: before permutation application | provides: branch classification for inspected color]
1. Use the branch classification from the inspection skill to determine which permutation rule to apply.
2. **K3 (B)**: If branch is BOTH_LEFT (positions 1-3), swap positions 3 and 5.  
   *Evidence*: Trajectory H02, step 1: `[B80, G19, B76, R52, G92, R67]` → `[B80, G19, G92, R52, B76, R67]` (swapped positions 3 and 5).
3. **K2 (R)**: If branch is BOTH_RIGHT (positions 4-6), swap positions 2 and 6.  
   *Evidence*: Trajectory H02, step 4: `[G19, B80, B76, G92, R52, R67]` → `[G19, R67, B76, G92, R52, B80]` (swapped positions 2 and 6).
4. **K1 (G)**: If branch is SPLIT (one in 1-3, one in 4-6), swap positions 1 and 3.  
   *Evidence*: Trajectory H02, step 3: `[B76, B80, G19, G92, R52, R67]` → `[G19, B80, B76, G92, R52, R67]` (swapped positions 1 and 3).

## Verification
- Confirm the branch classification matches the positions of the two cards of the inspected color.
- Validate that the permutation rule was applied correctly based on the branch.

## Constraints / Guardrails
- This skill assumes the branch classification is already determined by the inspection skill.
- Unresolved cases (e.g., K1 with BOTH_LEFT) should be tested in future steps.
- The trajectory did not reach the goal, suggesting the current rules may not yet suffice for full resolution.

## Output
- Modified queue state after applying the key-specific permutation rule based on the branch classification.
