---
name: state-prediction-q01-h13
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Key-specific Rearrangement Rules:**

1. **K1 (Red - R):**  
   - **BOTH_RIGHT** (both R cards in positions 4–6):  
     Swap the two R cards and move the **rightmost R** to the end.  
     *Evidence:* In trajectory H13, step 2: R cards at positions 4 (R41) and 5 (R37) → after K1, R37 moves to position 4 and R41 to position 6.

2. **K2 (Blue - B):**  
   - **BOTH_LEFT** (both B cards in positions 1–3):  
     Move the **rightmost B in the left half** to the end.  
     *Evidence:* In trajectory H13, step 3: B cards at positions 2 (B56) and 3 (B16) → after K2, B16 moves to position 6.  
   - **SPLIT** (one B in left, one in right):  
     Swap the two B cards.  
     *Evidence:* In trajectory H13, step 4: B cards at positions 2 (B56) and 6 (B16) → after K2, B16 moves to position 2 and B56 to position 6.

3. **K3 (Green - G):**  
   - **BOTH_LEFT** (both G cards in positions 1–3):  
     Move the **leftmost G** to the front and the **rightmost G** to the end.  
     *Evidence:* In trajectory H13, step 1: G cards at positions 1 (G9) and 2 (G5) → after K3, G5 moves to position 1 and G9 to position 6.  
   - **SPLIT** (one G in left, one in right):  
     Move the **rightmost G** to the end.  
     *Evidence:* In trajectory H13, step 5: G cards at positions 1 (G5) and 5 (G9) → after K3, G9 moves to position 6.

**Unresolved Cases:**  
- **K1 (R):** The rule for **BOTH_RIGHT** assumes a swap and move, but only one observed case exists. Further testing is needed to confirm consistency.  
- **K2 (B):** The **BOTH_LEFT** rule applies only when both B cards are in the left half. No evidence for **BOTH_RIGHT** or other cases in this trajectory.

**Applicability:**  
Use these rules to determine the effect of each key press based on the positions of the inspected color’s cards. Apply the corresponding rearrangement (swap, move to end, etc.) as per the observed patterns.
