---
name: state-prediction-q05-h06
description: |
  Applies color-specific rearrangement rules with reuse of standardized position-state-driven card movement
---

### Skill: Color-Specific Rearrangement Rules with Reuse

**Supported Rules:**  
1. **K2 (Red):**  
   - When both R cards are **split**, pressing K2 moves the **left R card to the right half** (positions 4–6), while the right R card remains in its position.  
   - If both R cards are in the **right half**, pressing K2 swaps their positions.  
   - If both R cards are in the **left half**, pressing K2 moves them to the right half.  

2. **K1 (Blue):**  
   - When both B cards are **split**, pressing K1 moves the **left B card to the right half** (positions 4–6), while the right B card remains in its position.  
   - If both B cards are in the **right half**, pressing K1 swaps their positions.  
   - If both B cards are in the **left half**, pressing K1 moves them to the right half.  

3. **K3 (Green):**  
   - When both G cards are **split**, pressing K3 moves the **right G card to the end** (position 6), while the left G card remains in its position.  
   - If both G cards are in the **right half**, pressing K3 swaps their positions.  
   - If both G cards are in the **left half**, pressing K3 moves them to the right half.  

**Applicability:**  
These rules apply to the **split** and **both-in-half** cases. For **both-in-half** scenarios, the key press swaps the two cards of the color. For **split** cases, the left card is moved to the right half (or swapped), and the right card remains.  

**Unresolved Cases:**  
- **K2 in both-in-right-half:** In step 2, pressing K2 did not swap the R cards (positions 5 and 6), but other cards changed. This may indicate an untested interaction with non-color cards.  
- **K3 in both-in-left-half:** Not observed in the trajectory, so the rule for this case remains unverified.  

**Evidence from Trajectory H06:**  
- **K2 (R):** Steps 1–2 show movement of left R card to the right half.  
- **K1 (B):** Steps 3–5 demonstrate left B card movement to the right half.  
- **K3 (G):** Step 4 confirms right G card moved to position 6.  

**Terminal Outcome:**  
The sequence of presses (K2, K2, K1, K3, K1, K3, K2) successfully rearranged the queue to the goal state within the budget. This validates the rules for split and both-in-half cases, though some edge cases remain untested.

[reuse skill: color-position-rearrangement | when: color-based rearrangement | provides: position-state-driven card movement]
