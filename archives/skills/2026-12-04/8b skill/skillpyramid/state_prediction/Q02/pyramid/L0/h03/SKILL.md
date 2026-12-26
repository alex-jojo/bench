---
name: state-prediction-q02-h03
description: |
  Skill: Color-Based Rearrangement Rules for Key Presses
---

### Skill: Color-Based Rearrangement Rules for Key Presses

**Supported Rules:**
1. **BOTH_LEFT (Color in positions 1-3):** Pressing the key for the color moves the **rightmost card** of that color to the **right end** (position 6).  
   - Example: Pressing **K3 (R)** on `["R84","G64","R30","B65","G98","B96"]` (R at 1 and 3) moves `R30` (position 3) to position 2, then `R84` (position 2) to position 3.  
   - Final step: Pressing **K2 (G)** on `["G98","G64","B65","B96","R84","R30"]` (G at 1 and 2) moves `G64` (position 2) to position 6, achieving the goal.

2. **BOTH_RIGHT (Color in positions 4-6):** Pressing the key for the color moves the **leftmost card** of that color to the **left end** (position 1).  
   - Example: Pressing **K1 (B)** on `["G64","R30","B65","G98","B96","R84"]` (B at 3 and 5) moves `B65` (position 3) to position 1, but this step did not change the queue (possibly due to split positions).

3. **SPLIT (One card in each half):** Pressing the key for the color may **swap the two cards** to the left and right ends.  
   - Example: Pressing **K1 (B)** on `["G64","R30","B65","G98","B96","R84"]` (B at 3 and 5) results in no change, suggesting this case is not fully tested.

**Unresolved Cases:**
- **Split positions** (e.g., B at 3 and 5) may have inconsistent behavior. The third step (no change) and fourth step (movement) suggest variability, but the evidence does not conclusively rule out alternative rules.  
- **Repeated presses** on the same key in BOTH_LEFT positions (e.g., K3) may not always trigger movement, as seen in step 2.

**Applicability:**  
Use these rules when the color's cards are in BOTH_LEFT or BOTH_RIGHT positions. For SPLIT cases, test additional examples to confirm behavior.  

**Citations:**  
- Trajectory H03: Steps 1, 4, 6 demonstrate BOTH_LEFT and BOTH_RIGHT effects.  
- Step 3 and 5 show SPLIT ambiguity.
