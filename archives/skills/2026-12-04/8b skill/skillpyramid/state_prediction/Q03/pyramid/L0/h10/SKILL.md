---
name: state-prediction-q03-h10
description: |
  Skill:
---

### Skill:  
**Rules for Key Actions in Trajectory H10**  
- **K3 (B)**: When both B cards are in the right half (positions 4–6), pressing K3 moves the left B card to position 2.  
- **K1 (G)**: When split (one G in left half, one in right half), pressing K1 moves the left G card to position 3.  
- **K2 (R)**: When split (one R in left half, one in right half), pressing K2 moves the left R card to the next position (e.g., from position 1 → 2, 2 → 3).  

**Applicability**:  
These rules are supported by the observed transitions in trajectory H10. For example:  
- In step 1, pressing K3 moved B59 (position 4) to position 2.  
- In step 2, pressing K1 moved G55 (position 1) to position 3.  
- In steps 3–4, pressing K2 shifted R13 (position 1 → 2 → 3).  

**Unresolved Cases**:  
- The effect of K3 when both B cards are in the left half or split remains untested.  
- Other scenarios for K1 and K2 (e.g., both cards in left/right half) are not addressed in this trajectory.  

**Evidence**:  
Trajectory H10 shows that these rules apply consistently for the observed cases. The terminal reward of 0 indicates the goal was not reached, but the steps provide valid evidence for the rules.
