---
name: state-prediction-q04-h01
description: |
  Skill: Rearrangement Rules for K2 (G) and K3 (B) with SPLIT case delegation
---

### Skill: Rearrangement Rules for K2 (G) and K3 (B) with SPLIT case delegation

#### Supported Rules:
1. **K3 (B) - BOTH_LEFT**:  
   - When both B cards are in positions 1–3 (left half), move the **rightmost B** to the front.  
   - *Example*: Trajectory H01, step 1: B18 (position 3) moved to front, B54 (position 2) shifted right.  

2. **K3 (B) - BOTH_RIGHT**:  
   - When both B cards are in positions 4–6 (right half), move the **rightmost B** to the front.  
   - *Example*: Trajectory H01, step 2: B54 (position 3) moved to front, B18 (position 2) shifted right.  

3. **K2 (G) - BOTH_RIGHT**:  
   - When both G cards are in positions 4–6 (right half), move the **rightmost G** to the front.  
   - *Example*: Trajectory H01, step 3: G93 (position 6) moved to front, G23 (position 4) shifted right.  

[reuse skill: split-case-right-to-left | when: K2 (G) - SPLIT | provides: SPLIT case rearrangement]

#### Unresolved Cases:
- **K2 (G) - SPLIT**: The exact mechanism for swapping (e.g., position-specific swaps or broader rearrangements) is not fully validated.  
- **K1 (R)**: No observations in the trajectory involve K1, so its behavior remains untested.  

#### Notes:
- The terminal reward (reward=1) confirms that the sequence of actions reached the goal state within the budget.  
- The skill assumes consistent rearrangement rules for the observed keys (K2, K3) but does not generalize to untested cases (e.g., K1, other splits).  

This skill is provisional and should be validated against additional trajectories for robustness.
