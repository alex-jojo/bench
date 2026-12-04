---
name: state-prediction-q04-h04
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Supported Rules:**
- **When the two cards of the inspected color are split (one in positions 1-3, one in 4-6), pressing the key moves the right card to the left half (positions 1-3), bringing it closer to the left card.**  
  - **K1 (R):** In step 1, the split reds (positions 1 and 4) → right red (R67) moved to position 3. In step 3, split reds (positions 1 and 6) → right red (R67) moved to position 5 (still in the second half, but closer to the left red).  
  - **K2 (G):** In step 2, split greens (positions 2 and 6) → right green (G19) moved to position 5.  
  - **K3 (B):** In step 4, split blues (positions 3 and 6) → right blue (B83) moved to position 4 (adjacent to the left blue at position 3).  

**Applicability:**  
- This rule applies when the two inspected cards are split. The movement of the right card to the left half is consistent across keys, though the exact position depends on current configuration.  

**Unresolved Cases:**  
- **BOTH_LEFT and BOTH_RIGHT scenarios:** No observations in the trajectory test what happens when the two cards are both in the left or right half.  
- **Consistency of movement:** While the right card is moved leftward in most cases, step 3 (K1) shows the right red moving from position 6 to 5 (still in the second half), which may suggest a more nuanced rule or exception.  

**Trajectory Evidence:**  
- **H04, step 1:** K1 pressed on split R → R67 moved from 4 → 3.  
- **H04, step 2:** K2 pressed on split G → G19 moved from 6 → 5.  
- **H04, step 4:** K3 pressed on split B → B83 moved from 6 → 4.  

**Conclusion:** The key actions prioritize moving the right card of the inspected color toward the left half when split, but further data is needed to confirm rules for non-split states or exact positional shifts.
