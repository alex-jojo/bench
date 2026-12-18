---
name: state-prediction-q09-h05
description: |
  Skill: Color-specific card movement rules for K1 (Red), K2 (Blue), and K3 (Green) in Q09 instance using position-based case detection
---

### Skill: Color-specific Card Movement Rules for Q09

**Supported Rules:**
1. **K3 (Green) - BOTH_LEFT (both cards in positions 1–3):**  
   [reuse skill: position-based-rearrangement | when: both-left | provides: position-based movement]  

2. **K2 (Blue) - SPLIT (one card in 1–3, one in 4–6):**  
   [reuse skill: position-based-rearrangement | when: split | provides: position-based movement]  

3. **K1 (Red) - SPLIT (one card in 1–3, one in 4–6):**  
   [reuse skill: position-based-rearrangement | when: split | provides: position-based movement]  

**Unresolved Cases:**  
- **K3 (Green) - BOTH_RIGHT (both cards in positions 4–6):** Not tested in this trajectory.  
- **K2 (Blue) - BOTH_LEFT or BOTH_RIGHT:** Not tested.  
- **K1 (Red) - BOTH_LEFT or BOTH_RIGHT:** Not tested.  

**Observations:**  
- The trajectory shows that pressing K3 (Green) with BOTH_LEFT shifts Green cards right by one position.  
- K2 (Blue) and K1 (Red) have no effect when cards are split, but K1 (Red) moves the left card in split cases.  
- The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps may still be valid.  

**Caveats:**  
- Rules are inferred from limited data; further testing is required for untested cases.  
- Actions that leave the queue unchanged (e.g., K2 in split cases) still cost an action.  

**Cited Trajectory:** H05 (steps 1–4).
