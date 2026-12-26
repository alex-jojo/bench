---
name: state-prediction-q03-h04
description: |
  Skill for Instance Q03 with color-branch permutation delegation
---

# State Prediction for Instance Q03

## Purpose
Apply key-specific permutation rules to the queue state when the inspected color cards are split between queue halves.

## When to Use
When the two cards of the inspected color (determined by key press) are split between positions 1–3 and 4–6 in the queue.

## Inputs / Expected Context
- Current queue state (six distinct cards with colors R, B, G, each appearing twice)
- Key pressed (K1, K2, K3) which determines inspected color (G, R, B)

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: key press | provides: branch classification]
2. If branch is SPLIT:
   - For **K1 (G)**: Reverse the first three positions
   - For **K2 (R)**: Rotate first three positions left by two (positions 3 → 1, 1 → 2, 2 → 3)
   - For **K3 (B)**: Set first three positions to [original[2], original[3], original[4]] and last three to [original[5], original[6], original[1]]

## Verification
- Confirm branch classification matches card positions
- Validate permutation matches rule for key and branch

## Constraints / Guardrails
- Only applies when branch is SPLIT (no evidence for other branches in this instance)
- Does not handle BOTH_LEFT or BOTH_RIGHT cases
- Depends on accurate branch classification from shared skill

## Output
- Modified queue state after applying key-specific permutation for SPLIT branch
