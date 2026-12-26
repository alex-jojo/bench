---
name: state-prediction-q03-h07
description: |
  Skill for Instance Q03 with reused color inspection logic
---

# State Prediction for Instance Q03

## Purpose
Apply permutation rules for key presses based on observed card positions and color branch classification.

## When to Use
When executing a key press (K1, K2, K3) in Instance Q03, after determining the branch for the key's assigned color.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice).
- The key pressed (K1, K2, K3) which determines the inspected color (G, R, B).

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: key pressed | provides: branch classification]
2. **Apply permutation based on key and branch:**
   - **K1 (G):**
     - **BOTH_LEFT:** Swap positions 1 ↔ 5.  
       *Evidence:* Trajectory H07, Step 4: Green cards at positions 2-3 (BOTH_LEFT) → swapped position 1 (R69) with 5 (B40).
     - **BOTH_RIGHT:** Swap positions 2 ↔ 6.  
       *Evidence:* Trajectory H07, Step 1: Green cards at positions 4-5 (BOTH_RIGHT) → swapped position 2 (R69) with 6 (R69 moved to 6, B40 to 2).
   - **K2 (R):**
     - **BOTH_RIGHT:** Swap positions 2 ↔ 6.  
       *Evidence:* Trajectory H07, Step 2: Red cards at positions 5-6 (BOTH_RIGHT) → swapped position 2 (B40) with 6 (R69).
     - **SPLIT:** Swap positions 1 ↔ 3.  
       *Evidence:* Trajectory H07, Step 6: Red cards at positions 2 and 5 (SPLIT) → swapped position 1 (G20) with 3 (B40).
   - **K3 (B):**
     - **SPLIT:** Rotate left by 1 (move position 1 to 6, shift others left).  
       *Evidence:* Trajectory H07, Step 3: Blue cards at positions 1 and 6 (SPLIT) → rotated left, moving B65 to 6 and B40 to 5.

## Verification
- Confirm the branch classification matches the positions of the two cards of the inspected color.
- Validate that the permutation rule for the key and branch is applied correctly to the queue state.

## Constraints / Guardrails
- This skill assumes the branch classification has already been determined by the reused inspect-color skill.
- Unresolved cases (e.g., untested branches for a key) remain uncertain and should be documented separately.

## Output
- Updated queue state after applying the permutation rule for the key and branch.
