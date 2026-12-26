---
name: state-prediction-q03-h15
description: |
  Skill for Instance Q03 with reused color inspection logic
---

# State Prediction for Instance Q03

## Purpose
Apply key-specific permutation rules to the queue state based on observed card positions and branch classification for the selected key.

## When to Use
When executing a key press (K1, K2, or K3) in the context of Instance Q03, after determining the branch for the key's assigned color.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice)
- The key pressed (K1, K2, K3), which determines the inspected color (G, R, B)
- The branch classification (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the inspected color

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: before permutation application | provides: branch classification for the key's color]
2. **Apply key-specific permutation rules** based on the determined branch:
   - **K1 (G):**
     - **SPLIT:** Apply order `[3, 2, 1, 4, 5, 6]` (e.g., step 2 of H15)
     - **BOTH_RIGHT:** Apply order `[1, 3, 4, 5, 6, 2]` (steps 5–6 of H15)
   - **K2 (R):**
     - **BOTH_RIGHT:** Apply order `[1, 6, 3, 4, 5, 2]` (step 3 of H15)
     - **SPLIT:** Apply order `[3, 1, 2, 4, 5, 6]` (step 4 of H15)
   - **K3 (B):**
     - **SPLIT:** Apply order `[2, 3, 4, 5, 6, 1]` (step 1 of H15)
3. **Update the queue state** according to the applied permutation rule.

## Verification
- Confirm that the branch classification was correctly determined by the reused skill
- Verify that the permutation rule matches the key and branch combination
- Ensure the queue state is updated according to the applied permutation

## Constraints / Guardrails
- Only supports SPLIT and BOTH_RIGHT branches for tested scenarios (BOTH_LEFT is unresolved)
- Does not handle untested branch permutations for any key
- Assumes the queue contains exactly two cards of each color (R, B, G)

## Output
- Updated queue state after applying the key-specific permutation rule for the selected branch
