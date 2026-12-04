---
name: state-prediction-q04-h06
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Supported Rules:**
- **K1 (R):** When both red cards are in the left half (positions 1–3), pressing **K1** rotates the right half (positions 4–6) **left by one**.  
  - *Evidence:* Trajectory H06 steps 1 and 2 show the right half [G44, B65, B34] → [B65, B34, G44] → [B34, G44, B65] after two K1 presses.  
- **K2 (G):** When both green cards are in the right half (positions 4–6), pressing **K2** moves the **first green** (position 4) to the front and the **second green** (position 6) to position 5.  
  - *Evidence:* Trajectory H06 step 5: [R82, R18, B34, G5, B65, G44] → [G44, R82, R18, B34, G5, B65].  
- **K3 (B):** When blue cards are split (one in left, one in right), pressing **K3** moves the **right blue** to the end and swaps it with the card in position 4.  
  - *Evidence:* Trajectory H06 step 4: [R82, R18, B34, G44, B65, G5] → [R82, R18, B34, G5, B65, G44].  

**Unresolved Cases:**
- **K1 (R):** Effects when both reds are in the right half (BOTH_RIGHT) or split (SPLIT) are untested.  
- **K2 (G):** Effects when greens are split or both in the left are untested.  
- **K3 (B):** Effects when both blues are in the left or right are untested.  

**Applicability:**  
The rules apply only to the observed configurations in H06. Other scenarios require further testing.  

**Terminal Outcome:**  
The trajectory failed to reach the goal, indicating the rules may not fully align with the target state.
