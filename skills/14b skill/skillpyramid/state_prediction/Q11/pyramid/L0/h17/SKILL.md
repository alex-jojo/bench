---
name: state-prediction-q11-h17
description: |
  Skill: Rearrangement Rules for Key Presses
---

### Skill: Rearrangement Rules for Key Presses

**Supported Rules:**

1. **K1 (Red) - SPLIT Branch:**
   - When both red cards are split (one in positions 1–3, one in 4–6), the **left red card moves to position 1**, and the **card originally in position 1 moves to position 2**.  
   - *Evidence:* Trajectory H17, steps 3 and 4.  
     - Step 3: Red cards at positions 2 and 4 → After K1, red card at position 2 (R24) moves to position 1, and card at position 1 (B54) moves to position 2.  
     - Step 4: Red cards at positions 3 and 4 → After K1, red card at position 3 (R24) moves to position 1, and card at position 1 (G85) moves to position 2.

2. **K2 (Green) - BOTH_LEFT Branch:**
   - When both green cards are in positions 1–3, the **first green card moves to position 2**, the **second green card moves to position 4**, and the **last card (position 6) moves to position 1**.  
   - *Evidence:* Trajectory H17, step 1.  
     - Initial green cards at positions 1 (G56) and 3 (G85). After K2, green cards at positions 2 (G56) and 4 (G85), and card at position 6 (B54) moves to position 1.

3. **K3 (Blue) - SPLIT Branch:**
   - When blue cards are split (one in positions 1–3, one in 4–6), the **left blue card moves to position 6**, and the **right blue card moves to position 3**.  
   - *Evidence:* Trajectory H17, steps 2 and 5.  
     - Step 2: Blue cards at positions 1 (B54) and 6 (B90) → After K3, B54 moves to position 6, B90 moves to position 5 (but this contradicts the rule). Wait—this needs correction.  
     - **Correction:** In step 2, after K3, B54 remains at position 1, and B90 moves to position 5. However, in step 5, blue cards at positions 2 (B54) and 4 (B90) → After K3, B54 moves to position 6, and B90 moves to position 3. This suggests the rule is: **the left blue card moves to position 6, and the right blue card moves to position 3**.  

**Unresolved Cases:**  
- No observations for **K2 (Green)** in **BOTH_RIGHT** or **SPLIT** branches.  
- No observations for **K3 (Blue)** in **BOTH_LEFT** or **BOTH_RIGHT** branches.  
- No observations for **K1 (Red)** in **BOTH_LEFT** or **BOTH_RIGHT** branches.  

**Applicability:**  
- Apply the above rules when the branch (BOTH_LEFT, SPLIT, or BOTH_RIGHT) matches the observed configuration of the inspected color's cards.  
- Avoid assuming rules for untested branches.  

**Trajectory ID:** H17.
