---
name: state-prediction-q03-h08
description: |
  Skill for Instance Q03 with branch determination reuse
---

# State Prediction for Instance Q03

## Purpose
Apply key-specific permutation rules to rearrange the queue based on inspected color and branch classification.

## When to Use
When executing a key press (K1, K2, K3) to rearrange the queue according to predefined rules for instance Q03.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice)
- The key pressed (K1, K2, K3)

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: key press | provides: branch classification]
2. Based on the key and determined branch, apply the following permutation rules:
   - **K1 (Green):**
     - **BOTH_LEFT**: Swap positions 1 ↔ 5 (tested in step 4)
     - **SPLIT**: Swap positions 1 ↔ 3 (tested in steps 2, 6)
     - **BOTH_RIGHT**: Unresolved (no observed behavior)
   - **K2 (Red):**
     - **BOTH_RIGHT**: Swap positions 2 ↔ 6 (tested in step 3)
     - **BOTH_LEFT/SPLIT**: Unresolved
   - **K3 (Blue):**
     - **BOTH_LEFT**: Swap positions 3 ↔ 5 (tested in step 1)
     - **SPLIT**: No change (tested in step 5)
     - **BOTH_RIGHT**: Unresolved
3. Execute the permutation and update the queue state.

## Verification
- Confirm the branch classification matches the positions of the inspected color's cards
- Validate that tested permutation rules produce the expected queue rearrangement
- Track unresolved cases for further testing

## Constraints / Guardrails
- Only apply permutation rules for tested branches (unresolved cases require additional validation)
- Maintain the original queue card IDs while rearranging positions
- Terminal reward of 1 confirms successful rule application

## Output
- Modified queue state after applying the key-specific permutation rule
