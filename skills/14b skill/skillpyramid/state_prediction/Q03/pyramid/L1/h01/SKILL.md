---
name: state-prediction-q03-h01
description: |
  Skill for Instance Q03
---

# State Prediction for Instance Q03

## Purpose
Apply confirmed permutation rules for key presses based on inspected color branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) and card positions.

## When to Use
When executing a key press (K1, K2, or K3) and needing to apply a permutation based on the current queue state.

## Inputs / Expected Context
- Current queue state (six distinct cards with colors R, B, G, each appearing twice)
- Selected key (K1, K2, or K3)

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: key press | provides: branch classification]
2. Based on the key and determined branch, apply the confirmed permutation rule:
   - **K1 (G):**
     - **BOTH_LEFT**: Swap positions 1 ↔ 5 (observed in step 6, trajectory H01)
     - **SPLIT**: Swap positions 1 ↔ 3 (observed in step 4, trajectory H01)
   - **K2 (R):**
     - **BOTH_LEFT**: Swap positions 1 ↔ 6 (observed in steps 1–2, trajectory H01)
     - **BOTH_RIGHT**: Swap positions 2 ↔ 6 (observed in step 5, trajectory H01)
   - **K3 (B):**
     - **BOTH_LEFT**: Swap positions 3 ↔ 5 (observed in step 3, trajectory H01)
     - **SPLIT**: Apply unconfirmed rule (observed conflicting outcomes: swap 1 ↔ 6 or no change)

## Verification
- Confirm the branch classification matches the current queue state via the reused skill.
- Verify the permutation matches the confirmed rules for the key and branch.

## Constraints / Guardrails
- Only apply confirmed rules (avoid assumptions for untested cases):
  - K1: Unconfirmed case for BOTH_RIGHT
  - K2: Unconfirmed case for SPLIT
  - K3: Unconfirmed cases for BOTH_RIGHT and SPLIT
- Do not assume unobserved permutations; treat unresolved cases as undefined.

## Output
- Updated queue state after applying the confirmed permutation rule (if applicable).
