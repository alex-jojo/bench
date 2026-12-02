---
name: state-prediction-q07-h11
description: |
  Skill: Color-based Rearrangement Rules for K1 and K2 with case delegation
---

## Skill: Color-based Rearrangement Rules for K1 and K2 with case delegation

**Supported Rules:**
- **K1 (Blue):** When both Blue cards are in the right half (positions 4–6), the left Blue card is moved to the left half (position 2), while the right Blue card remains in its original position.  
  *Example:* Trajectory H11, step 1: Blue cards at positions 4 (B36) and 6 (B99) → B36 moves to position 2, B99 stays at 6.  

- **K2 (Red):** When both Red cards are in the left half (positions 1–3), they are swapped to the right half (positions 4–5).  
  *Example:* Trajectory H11, step 4: Red cards at positions 1 (R68) and 3 (R35) → R68 moves to position 4, R35 moves to position 5.  

**Unresolved Cases:**  
- **K1 (Blue):** Behavior when both Blue cards are in the left half (BOTH_LEFT) or split (SPLIT) is untested.  
- **K2 (Red):** Rules for SPLIT or BOTH_RIGHT scenarios (e.g., step 2, step 5) are not confirmed.  
- **K3 (Green):** No observations in this trajectory; its behavior remains unknown.  

**Applicability:**  
These rules apply specifically to the observed conditions in trajectory H11. Other cases (e.g., different color distributions or key presses) require further testing.  

## Workflow
1. [reuse skill: color-position-case-handling | when: determining color position cases | provides: BOTH_LEFT/BOTH_RIGHT/SPLIT classification]  
2. Based on the classified case and inspection_colors mapping, apply color-specific transformation rules:  
   - For K1 (Blue) in BOTH_RIGHT: Move left Blue card to position 2.  
   - For K2 (Red) in BOTH_LEFT: Swap Red cards to positions 4 and 5.  
3. Execute the transformation and update the queue state.  

## Constraints / Guardrails
- Relies on color-position-case-handling for case classification.  
- Assumes consistent rearrangement rules for the same key and case across all instances.  
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.
