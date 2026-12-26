---
name: state-prediction-q01-h17
description: |
  Provisional Skill: Key Press Effects Based on Color and Position
---

### Provisional Skill: Key Press Effects Based on Color and Position

**Supported Rules:**
1. **K1 (Red):**
   - **Split (one left, one right):** Moves the right Red card to the front, pushing the left Red card to the second position.  
     *Example:* In H17, pressing K1 on `["R44","G72","B79","R61","G61","B12"]` (split R at positions 1 and 4) resulted in `["R61","R44","G72","B79","G61","B12"]`.
   - **Both Right:** Moves the left Red card to the front.  
     *Example:* If R cards were in positions 4 and 5, pressing K1 would move the left R (position 4) to front.

2. **K2 (Blue):**
   - **Both Right:** Moves the left Blue card to the front.  
     *Example:* In H17, pressing K2 on `["R61","R44","G72","B79","G61","B12"]` (B at 4 and 6) resulted in `["B79","R61","R44","G72","G61","B12"]`.
   - **Split (one left, one right):** Swaps the two Blue cards.  
     *Example:* Pressing K2 on `["B79","R61","R44","G72","G61","B12"]` (B at 1 and 6) swapped them to `["B12","R61","R44","G72","G61","B79"]`.

3. **K3 (Green):**
   - **Both Right:** Swaps the two Green cards.  
     *Example:* In H17, pressing K3 on `["B12","R61","R44","G72","G61","B79"]` (G at 4 and 5) resulted in `["B12","R61","R44","G61","G72","B79"]`.

**Unresolved Cases:**
- **K1 (Red) when both cards are in the left half (positions 1–3):** No evidence from H17.  
- **K2 (Blue) when both cards are in the left half (positions 1–3):** No evidence from H17.  
- **K3 (Green) when both cards are in the left half (positions 1–3):** No evidence from H17.  

**Observations:**
- The trajectory H17 did not reach the goal within the budget, but intermediate steps validated the rules for split and right-aligned cards.  
- The skill assumes consistent rearrangement rules for the same key and case, as per the problem statement.  

**Caveats:**  
- A single example (H17) cannot establish rules for all configurations.  
- Unresolved cases may require further testing with different initial queues.
