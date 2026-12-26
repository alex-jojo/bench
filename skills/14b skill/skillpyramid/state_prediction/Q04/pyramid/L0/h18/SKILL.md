---
name: state-prediction-q04-h18
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**

- **K1 (Red):**
  - **SPLIT**: When red cards are in positions 2 and 4, pressing K1 swaps the red card in position 4 with position 3, and the card in position 3 moves to position 5. (Observed in step 3 of trajectory H18.)
  - **BOTH_LEFT**: When both red cards are in positions 2 and 3, pressing K1 rearranges positions 4–6 (e.g., [B24, G39, G7] → [G39, G7, B24]). (Observed in step 4 of trajectory H18.)

- **K2 (Green):**
  - **BOTH_LEFT**: When green cards are in positions 2 and 3, pressing K2 moves them to positions 3 and 4, swapping with the card in position 4 (e.g., [G39, G7, R55] → [G7, R55, G39]). (Observed in step 1 of trajectory H18.)

- **K3 (Blue):**
  - **SPLIT**: When blue cards are in positions 1 and 5, pressing K3 swaps the cards in positions 4 and 6 (e.g., [G39, R57] → [R57, G39]). (Observed in step 2 of trajectory H18.)

**Unresolved Cases:**
- No evidence yet for K1 when both red are in the right (BOTH_RIGHT) or K2/K3 when their colors are in BOTH_RIGHT.  
- The exact mechanics of K1’s rearrangement for positions 4–6 when red are in the left remain partially ambiguous (e.g., whether it’s a rotation or swap).  

**Applicability:**
- Use the above rules for the observed branches. Avoid assumptions for untested cases.  

**Trajectory Evidence:**
- Trajectory H18 confirms the rules for K1 (SPLIT/BOTH_LEFT), K2 (BOTH_LEFT), and K3 (SPLIT).
