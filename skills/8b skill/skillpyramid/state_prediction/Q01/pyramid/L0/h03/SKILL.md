---
name: state-prediction-q01-h03
description: |
  Skill: Card Rearrangement via Key Presses
---

### Skill: Card Rearrangement via Key Presses

**Rules:**
1. **Split Case (One card in each half):** Pressing a key swaps the two cards of its color.  
   - Example: Pressing **K2 (B)** when B cards are split (e.g., positions 3 and 5) swaps their positions (e.g., B59 at 3 and B33 at 5 → B33 at 3 and B59 at 5).  
   - *Evidence:* Step 2 (B split → swap), Step 3 (R split → swap).

2. **Same-Half Case (Both cards in left or right half):** Pressing a key moves the two cards to the **ends** of the queue (front and back).  
   - **BOTH_LEFT (positions 1–3):** Move one card to the front, the other to the back.  
     - Example: Pressing **K3 (G)** when G cards are in positions 1 and 2 → G62 at front, G16 at back.  
     - *Evidence:* Step 1 (G BOTH_LEFT → G62 front, G16 back).  
   - **BOTH_RIGHT (positions 4–6):** Move one card to the front, the other to the back.  
     - Example: Pressing **K2 (B)** when B cards are in positions 4 and 5 → B33 at front, B59 at back.  
     - *Evidence:* Step 4 (B BOTH_RIGHT → B33 front, B59 back).  

**Applicability:**  
- These rules apply to **any key press** (K1–K3) based on the color inspected by the key.  
- The **same key and case** always use the same rearrangement rule (e.g., K2 always swaps split B cards, moves BOTH_LEFT/BOTH_RIGHT B cards to ends).  

**Unresolved Cases:**  
- **Ambiguity in "Ends" Direction:** For BOTH_LEFT/BOTH_RIGHT, the exact order (e.g., which card goes front/back) depends on their initial positions. For example, in Step 1, G62 (earlier in the queue) moved to front, while G16 (later) moved to back. This suggests the rule prioritizes the **earlier card in the queue** for front placement. However, this is not tested beyond the given trajectory.  
- **Multiple Keys Interacting:** The trajectory does not explore scenarios where multiple keys are pressed in sequence to affect overlapping card positions.  

**Citations:**  
- Trajectory `H03` steps 1–4 demonstrate the rules for both split and same-half cases.  
- The terminal reward `0` confirms the goal was not achieved within the budget, but the steps themselves validate the key press effects.  

**Conclusion:**  
The rules are **supported by the observed transitions** but **do not account for edge cases** (e.g., reversed order in ends, overlapping key interactions). Future testing is needed to resolve ambiguities.
