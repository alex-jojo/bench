---
name: state-prediction-q03-h18
description: |
  Skill for Instance Q03 with reused color inspection logic
---

# State Prediction for Instance Q03

## Purpose
Apply confirmed permutation rules for K1 (G) and K3 (B) based on card positions, using a reused color inspection and branch determination workflow.

## When to Use
When executing key presses for K1 (G) or K3 (B) in Instance Q03, with confirmed branch conditions (BOTH_RIGHT for K1, SPLIT for K3).

## Inputs / Expected Context
- Current queue state (six distinct cards with colors R, B, G, each appearing twice)
- Key pressed (K1, K2, K3) with associated inspection color (G, R, B)

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: key press | provides: branch classification]
2. For **K1 (G)**:
   - If branch is **BOTH_RIGHT** (both green cards in positions 4–6), rotate positions 2–6 **left by one**.
3. For **K3 (B)**:
   - If branch is **SPLIT** (one blue card in left half, one in right half), rotate the **entire queue left by one**.
4. For **K2 (R)**:
   - Only one SPLIT case observed (Step 5). The left red card (R39) moved to position 1, but insufficient data to confirm a general rule.

## Verification
- Confirm branch classification matches the positions of the two inspected cards via the reused skill.
- Validate that confirmed permutation rules (K1/BOTH_RIGHT, K3/SPLIT) produce the expected queue rearrangement.

## Constraints / Guardrails
- Permutation rules are only applied for confirmed branch conditions (K1/BOTH_RIGHT, K3/SPLIT).
- K2 behavior remains untested and should not be assumed without further evidence.
- The reused skill handles color inspection and branch classification but does not apply permutations directly.

## Output
- Updated queue state after applying confirmed permutation rules for K1 (G) or K3 (B), based on branch classification.
