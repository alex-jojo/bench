---
name: state-prediction-q04-h04
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**  
- **K1 (R) - SPLIT**: When both R cards are split (one in positions 1-3, one in 4-6), the rearrangement rule is `[1, 2, 4, 5, 6, 3]`.  
- **K2 (G) - SPLIT**: When both G cards are split, the rearrangement rule is `[1, 2, 4, 5, 6, 3]`.  
- **K3 (B) - SPLIT**: When both B cards are split, the rearrangement rule is `[1, 2, 3, 6, 5, 4]`.  

**Applicability:**  
These rules apply when the inspected color’s two cards are in opposite halves of the queue (SPLIT). The observed trajectories (H04) confirm these rules for all three keys.  

**Unresolved Cases:**  
- **BOTH_LEFT** and **BOTH_RIGHT** branches for any key are untested in this instance. No evidence rules them out, but they remain unconfirmed.  

**Evidence:**  
- Trajectory H04 steps 1–6 confirm the SPLIT rules for K1, K2, and K3.  
- The terminal reward of 1 indicates the goal was reached via these rules.  

**Note:** A single example does not establish universal rules for other branches. Future tasks should test additional branches (BOTH_LEFT, BOTH_RIGHT) for completeness.
