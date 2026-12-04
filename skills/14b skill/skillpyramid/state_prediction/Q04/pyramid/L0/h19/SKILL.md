---
name: state-prediction-q04-h19
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Key Actions and Observed Effects:**

1. **K1 (Red):**
   - **BOTH_LEFT (both red cards in positions 1–3):** Swaps the first non-red card in the right half (positions 4–6) with the last position (position 6).  
     *Example:* In step 5, red cards were in positions 1 and 2. Pressing K1 swapped G46 (position 4) with B88 (position 6).
   - **SPLIT (one red in left, one in right):** Moves the left red to position 1 and the right red to position 6.  
     *Example:* In step 3, red cards were in positions 3 (left) and 5 (right). Pressing K1 moved R44 to position 1 and R58 to position 6.

2. **K2 (Green):**
   - **SPLIT (one green in left, one in right):** Moves the right green to position 3 (left half) and swaps the card previously in position 3 to position 6.  
     *Example:* In step 2, green cards were in positions 2 (left) and 4 (right). Pressing K2 moved G29 to position 3 and R44 (position 3) to position 6.
   - **BOTH_LEFT (both green in positions 1–3):** Swaps the first non-green in the right half (position 4) with position 2.  
     *Example:* In step 4, green cards were in positions 2 and 3. Pressing K2 swapped G46 (position 2) with R58 (position 4).

3. **K3 (Blue):**
   - **SPLIT (one blue in left, one in right):** Moves the right blue to position 6 (end).  
     *Example:* In step 1, blue cards were in positions 1 (left) and 4 (right). Pressing K3 moved B27 to position 6.
   - **BOTH_RIGHT (both blue in positions 4–6):** Swaps the first non-blue in the left half (position 1) with position 3.  
     *Example:* In step 6, blue cards were in positions 4 and 5. Pressing K3 moved G29 (position 3) to position 2 and B27 (position 4) to position 3.

**Unresolved Cases:**
- **K1 (BOTH_RIGHT):** No observed case where both red cards are in the right half.
- **K2 (BOTH_RIGHT):** No observed case where both green cards are in the right half.
- **K3 (BOTH_LEFT):** No observed case where both blue cards are in the left half.

**Applicability:**  
These rules apply to the observed cases in trajectory **H19**. Other scenarios (e.g., K1 with both red in the right, K2 with both green in the right, or K3 with both blue in the left) are untested and may follow different rules.
