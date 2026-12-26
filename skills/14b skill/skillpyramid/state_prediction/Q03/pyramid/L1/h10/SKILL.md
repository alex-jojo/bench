---
name: state-prediction-q03-h10
description: |
  Skill for Instance Q03 with color inspection delegation
---

# State Prediction for Instance Q03

## Purpose
Apply key-specific permutation rules to the queue state based on the inspected color's branch classification.

## When to Use
When executing a key press (K1, K2, K3) in Instance Q03 and needing to apply the corresponding permutation rule.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice)
- The key pressed (K1, K2, K3)

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: key press | provides: branch classification]
2. **Apply permutation rule** based on the key and determined branch:
   - **K1 with SPLIT**: Swap positions **1 ↔ 3**  
     *Evidence:* Confirmed in trajectory H10 with G cards at positions 1 and 4.
   - **K2 with SPLIT**: Rotate positions **1 → 2 → 3 → 1** (clockwise)  
     *Evidence:* Validated in trajectory H10 with R cards at positions 1/5 and 2/5.
   - **K3 with BOTH_RIGHT**: Swap positions **2 ↔ 4**  
     *Evidence:* Observed in trajectory H10 with B cards at positions 4 and 6.

## Verification
- Confirm the branch classification matches the queue state for the inspected color.
- Validate that the permutation rule execution aligns with the confirmed evidence.

## Constraints / Guardrails
- Only applies to tested scenarios (K1/SPLIT, K2/SPLIT, K3/BOTH_RIGHT).
- Unresolved cases (e.g., K1/BOTH_LEFT, K3/SPLIT) remain unimplemented.
- Assumes correct branch classification from the reused skill.

## Output
- Modified queue state after applying the key-specific permutation rule.
