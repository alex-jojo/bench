---
name: state-prediction-q05-h19
description: |
  Skill: Card Rearrangement Rules for Keys K1, K2, K3 (with base reuse)
---

### Skill: Card Rearrangement Rules for Keys K1, K2, K3

**Observed Rules Based on Trajectory H19:**

1. **K1 (Blue)**  
   - **BOTH_LEFT** (both blue cards in positions 1–3):  
     Swap positions 3 and 5 (e.g., step 4: R15 ↔ G42).  
   - **SPLIT** (one blue in 1–3, one in 4–6):  
     Swap positions 2 and 4 (e.g., step 2: R12 ↔ R15, B57 ↔ B48).  

2. **K2 (Red)**  
   - **BOTH_RIGHT** (both red cards in positions 4–6):  
     Swap positions 2 and 4 (e.g., step 5: R12 ↔ B57).  
   - **SPLIT** (one red in 1–3, one in 4–6):  
     Swap the two red cards (e.g., step 6: R12 ↔ R15).  

3. **K3 (Green)**  
   - **BOTH_LEFT** (both green in 1–3):  
     Move the second green card to position 6 and shift others right (e.g., step 1: G42 → position 6).  
   - **BOTH_RIGHT** (both green in 4–6):  
     Swap positions 1 and 4 (e.g., step 3: R12 ↔ B48).  

**Unresolved Cases:**  
- K1/SPLIT and K3/BOTH_LEFT rules are based on single observations and may not generalize.  
- No evidence for K3/SPLIT or K2/BOTH_LEFT scenarios in this trajectory.  

**Applicability:**  
Use these rules to guide key presses when the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) matches the observed conditions. Verify with additional data for untested cases.  

**Trajectory Evidence:**  
- H19: Steps 1–6 confirm the above rules for K1, K2, and K3 in specific branches.

## Workflow
1. [reuse skill: color-branch-rearrangement | when: key press with branch type | provides: queue rearrangement]
2. Apply the specific permutation rules documented in the observed cases above, using the base component to execute the rearrangement.
3. Verify the queue state against the expected outcome for the key and branch type.

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key and branch type, as documented in the observed cases, using the base component's execution.

## Constraints / Guardrails
- This skill assumes the base component `color-branch-rearrangement` correctly identifies the branch type and triggers the appropriate permutation.
- Specific permutation rules (e.g., swapping 3 and 5 for K1/BOTH_LEFT) are defined in this skill's observed cases.
- Unresolved cases (e.g., K3/SPLIT) require additional verification before use.
- Only applicable when exactly two cards of the inspected color exist in the queue.
