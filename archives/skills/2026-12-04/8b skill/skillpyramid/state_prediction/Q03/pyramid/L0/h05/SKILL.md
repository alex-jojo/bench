---
name: state-prediction-q03-h05
description: |
  Skill: Rearrangement Rules for Key Presses in Instance Q03
---

### Skill: Rearrangement Rules for Key Presses in Instance Q03

#### Supported Rules:
1. **K2 (R) - BOTH_LEFT**:  
   - When both R cards are in positions 1–3 (BOTH_LEFT), pressing K2 moves them to positions 2 and 4.  
   - *Example*: Trajectory H05, step 1: Initial positions [R76 (1), R33 (3)] → After press: [R76 (2), R33 (4)].

2. **K1 (G) - SPLIT**:  
   - When G cards are split (one in 1–3, one in 4–6), pressing K1 moves the left G card to the middle (position 3).  
   - *Example*: Trajectory H05, step 2: Initial positions [G22 (1), G97 (6)] → After press: [G22 (3), G97 (6)].

3. **K3 (B) - SPLIT**:  
   - When B cards are split (one in 1–3, one in 4–6), pressing K3 moves the left B card to position 4.  
   - *Example*: Trajectory H05, step 3: Initial positions [B43 (1), B5 (5)] → After press: [B5 (4), B43 (6)].

#### Applicability:
- These rules apply specifically to the observed cases in trajectory H05.  
- **Unresolved Cases**:  
  - **K1 (G) - SPLIT**: In step 4, pressing K1 when G cards are at positions 2 and 5 (split) did not alter their positions, suggesting ambiguity in the rule.  
  - **Other Scenarios**: Rules for BOTH_RIGHT or additional SPLIT configurations (e.g., both cards in second half) are not tested here.  

#### Notes:
- The terminal reward (1) in H05 confirms the sequence of presses achieved the goal.  
- The skill assumes these rules are consistent within the instance but cannot generalize to all possible card arrangements.  
- Alternative explanations (e.g., swapping cards or other movement patterns) remain possible but are not ruled out by this single trajectory.  

**Cite**: Trajectory H05, steps 1–4.
