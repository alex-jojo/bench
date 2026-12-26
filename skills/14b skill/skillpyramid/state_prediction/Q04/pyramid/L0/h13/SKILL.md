---
name: state-prediction-q04-h13
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**

1. **K1 (R):**
   - **BOTH_LEFT**: When both R cards are in positions 1–3, the right half (positions 4–6) rotates left by one.  
     *Example: In step 7, [B48, B19, G59] → [B19, G59, B48].*
   - **SPLIT**: When R cards are split (one in 1–3, one in 4–6), the rightmost R moves to front, and the left R shifts to position 4.  
     *Example: In step 4, R85 (position 6) → front; R19 (position 3) → position 4.*

2. **K2 (G):**
   - **BOTH_RIGHT**: When both G cards are in positions 4–6, the rightmost G moves to front, and the other G shifts to position 5.  
     *Example: In step 2, G59 (position 6) → front; G13 (position 4) → position 5.*

3. **K3 (B):**
   - **BOTH_LEFT**: When both B cards are in positions 1–3, they swap positions, and the first card moves to position 2.  
     *Example: In step 1, B48 and B19 swap; R19 (position 1) → position 3.*
   - **BOTH_RIGHT**: When both B cards are in positions 4–6, they shift left by one, and the card in position 2 moves to the end.  
     *Example: In step 6, B48 and B19 shift left; G59 (position 2) → position 6.*

**Unresolved Cases:**  
- No evidence for K1 in **BOTH_RIGHT** or K2 in **SPLIT**.  
- No evidence for K3 in **SPLIT**.  

**Citations:**  
- Trajectory H13 steps 1–7 (observed transitions).  
- Terminal reward confirms the goal was reached.  

**Note:** These rules apply to the observed conditions in H13. Other scenarios may require further testing.
