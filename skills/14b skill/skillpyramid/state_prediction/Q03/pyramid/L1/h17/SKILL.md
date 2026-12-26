---
name: state-prediction-q03-h17
description: |
  Skill for Instance Q03 with reused color inspection logic
---

# State Prediction for Instance Q03

## Purpose
Apply permutation rules for K2 (Red) and K3 (Blue) based on card positions, using a reusable color inspection system.

## When to Use
When executing key presses for K2 or K3 in Instance Q03, after determining the branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) via color inspection.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice)
- The key pressed (K2 or K3), which determines the inspected color (R or B)
- The branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) determined by [reuse skill: inspect-color-determine-branch-for-permutation | when: before permutation | provides: branch classification]

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: before permutation | provides: branch classification]
2. For **K2 (Red)**:
   - *If branch is BOTH_RIGHT*: Swap cards in **positions 2 and 6** (e.g., G56 ↔ R7 in trajectory H17, step 1)
3. For **K3 (Blue)**:
   - *If branch is BOTH_LEFT*: Move blue card in **position 3 to position 5** (e.g., B70 → position 5 in trajectory H17, step 4)
   - *If branch is SPLIT*: Move each blue card **left by one position**. If moving left would go beyond position 1, move to **position 6** (e.g., B34 → position 2 and B70 → position 4 in trajectory H17, step 2)

## Verification
- Confirm branch classification matches [reuse skill: inspect-color-determine-branch-for-permutation | when: before permutation | provides: branch classification]
- Validate permutation results against known trajectories (H17 steps 1, 2, 4, 5)

## Constraints / Guardrails
- Only applies to K2 (Red) and K3 (Blue) in Instance Q03
- Does not handle K1 (Green) or unresolved cases (e.g., K3's BOTH_RIGHT branch)
- Depends on accurate branch classification from the reused inspection skill

## Output
- Modified queue state after applying K2 or K3 permutation rules
