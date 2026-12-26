---
name: state-prediction-q08-h01
description: |
  Card Rearrangement Rules for K1, K2, K3 with position-case detection
---

## Provisional Skill: Card Rearrangement Rules for K1, K2, K3

### Supported Rules
1. **K1 (G) - BOTH_RIGHT**:  
   [reuse skill: detect-position-case-and-move | when: G cards are in positions 4–6 | provides: position-case detection and movement]  
   *Evidence*: Trajectory H01 steps 1–2 (initial G positions 4 and 6 → G55 moves to position 1 after K1 press).

2. **K2 (R) - SPLIT**:  
   [reuse skill: detect-position-case-and-move | when: R cards are split | provides: position-case detection and movement]  
   *Evidence*: Trajectory H01 step 3 (R60 at position 3 and R86 at 5 → R60 moves to 2, R86 to 4 after K2 press).

3. **K3 (B) - SPLIT**:  
   [reuse skill: detect-position-case-and-move | when: B cards are split | provides: position-case detection and movement]  
   *Evidence*: Trajectory H01 step 4 (B11 at 3, B94 at 6 → B94 moves to position 1 after K3 press).

### Unresolved Cases
- **K1 (G) - BOTH_LEFT or SPLIT**:  
  No evidence from H01 to confirm rules for G cards in left half or split positions.  
- **K2 (R) - BOTH_LEFT/BOTH_RIGHT**:  
  Untested scenarios where R cards are both in the same half.  
- **K3 (B) - BOTH_LEFT/BOTH_RIGHT**:  
  Untested scenarios for B cards in left or right halves.  

### Applicability
These rules apply only to the observed conditions in H01. Other configurations (e.g., different card positions or keys) require further validation.  
*Trajectory ID: H01*  
*Terminal Reward: 1 (Goal achieved within budget)*
