---
name: state-prediction-q11-h13
description: |
  Skill: Key Press Effects Based on Color Positioning (reusing color-position-swap)
---

### Skill: Key Press Effects Based on Color Positioning (reusing color-position-swap)

#### Supported Rules:
1. **K3 (Blue)**:  
   - **BOTH_RIGHT**: When both blue cards are in positions 4–6, pressing K3 triggers [reuse skill: color-position-swap | when: BOTH_RIGHT | provides: move both cards to left half].  
   - *Example*: In trajectory H13, pressing K3 on `["R19","G65","R92","B33","G1","B31"]` (B33 at 4, B31 at 6) resulted in both blue cards moving to positions 4 and 5.  

2. **K1 (Red)**:  
   - **SPLIT**: When one red card is in the left half (1–3) and the other in the right half (4–6), pressing K1 triggers [reuse skill: color-position-swap | when: SPLIT | provides: move right-half card to left half].  
   - *Example*: In trajectory H13, pressing K1 on `["B31","R19","G65","B33","G1","R92"]` (R19 at 2, R92 at 6) shifted R92 to position 5.  

3. **K2 (Green)**:  
   - **SPLIT**: When green cards are split (one in left, one in right), pressing K2 triggers [reuse skill: color-position-swap | when: SPLIT | provides: move right-half card to left half].  
   - *Example*: In trajectory H13, pressing K2 on `["B31","R19","G65","B33","G1","R92"]` (G65 at 3, G1 at 5) moved G1 to position 4.  

#### Unresolved Cases:
- **K2 (Green)**: The observed effect in step 3 (swapping non-green cards) contradicts the split rule for K2. This could indicate alternative behavior (e.g., swapping adjacent cards) or an untested exception.  
- **K3 (Blue)**: The rule for BOTH_RIGHT only applies to the first step in the trajectory; further validation is needed to confirm consistency.  

#### Applicability:
- These rules apply to the specific color-positioning scenarios observed in trajectory H13. Other cases (e.g., BOTH_LEFT, SPLIT with different card distributions) require additional data.  
- The terminal reward (reward=1) confirms the sequence of steps achieved the goal, validating the observed effects as part of the solution path.  

#### Citation:
- Trajectory H13: Steps 1–4 demonstrate the rules for K3 (BOTH_RIGHT), K1 (SPLIT), and K2 (SPLIT). Step 3’s ambiguous effect for K2 highlights unresolved possibilities.
