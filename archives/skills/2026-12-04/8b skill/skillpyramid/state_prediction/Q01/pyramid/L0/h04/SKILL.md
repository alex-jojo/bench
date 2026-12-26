---
name: state-prediction-q01-h04
description: |
  Skill: Color-Specific Rearrangement Rules Based on Positional Context
---

### Skill: Color-Specific Rearrangement Rules Based on Positional Context

**Supported Rules:**
1. **BOTH_LEFT (Same Half - Left):**  
   - Pressing the key for a color swaps the two cards of that color if they are both in the left half (positions 1–3).  
   - *Example:* In step 2, pressing **K1** (R) swapped R70 (pos 2) and R86 (pos 3) to positions 2 and 3.  
   - *Unresolved:* Step 1 (K3 on G) moved G93 to the end and G29 to the front, which does not match a simple swap. This may indicate an alternative rule for BOTH_LEFT or a special case.

2. **BOTH_RIGHT (Same Half - Right):**  
   - Pressing the key for a color moves the **leftmost** card of the color to the front of the queue, leaving the other in place.  
   - *Example:* In step 3, pressing **K2** (B) moved B97 (pos 4) to position 1, while B30 (pos 5) remained.  
   - *Unresolved:* The second B card (B30) was not moved, suggesting the rule applies only to the leftmost card in the right half.

3. **SPLIT (One in Left, One in Right):**  
   - Pressing the key for a color moves the **leftmost** card of the color to the front of the queue.  
   - *Examples:*  
     - Step 4: Pressing **K1** (R) moved R86 (pos 3) to position 1.  
     - Step 5: Pressing **K1** (R) moved R70 (pos 4) to position 1.  
     - Step 6: Pressing **K2** (B) moved B97 (pos 1) to position 1 (no change), but B30 (pos 5) remained.  
   - *Unresolved:* Step 6's outcome suggests ambiguity when the left card is already at the front.

**Applicability:**  
- These rules apply to all key presses in the trajectory. The same key and case (BOTH_LEFT, BOTH_RIGHT, SPLIT) consistently use the same rearrangement rule.  
- **Untested Possibility:** The rule for BOTH_LEFT may involve moving one card to the end and the other to the front (as seen in step 1), which is not observed in other steps. This requires further validation.  

**Citations:**  
- Trajectory H04, steps 1–7.  
- Observations of queue transitions before and after each key press.  

**Unresolved Cases:**  
- The exact behavior for BOTH_LEFT in step 1 (G cards) differs from other BOTH_LEFT cases.  
- The interaction between split cases and the front position (e.g., step 6) is ambiguous.  

This skill is based on observed patterns in the trajectory and does not assume untested generalizations.
