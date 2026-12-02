---
name: state-prediction-q01-h20
description: |
  Skill: Card Rearrangement Rules for K1, K2, K3
---

### Skill: Card Rearrangement Rules for K1, K2, K3  

**Supported Rules:**  
1. **K1 (Red):**  
   - **Both Left (positions 1–3):** Swaps the two R cards.  
   - **Split (one in 1–3, one in 4–6):** Swaps the two R cards.  
   - **Both Right (positions 4–6):** Swaps the two R cards.  
   *Evidence:* Steps 3–5 (split and both-right cases) show R cards being swapped.  

2. **K2 (Blue):**  
   - **Both Right (positions 4–6):** Moves the left B card to the front (position 1), leaving the right B card in place.  
   *Evidence:* Step 1 (both-right case) moved B90 (position 4) to front, while B3 (position 6) remained.  

3. **K3 (Green):**  
   - **Both Right (positions 4–6):** Swaps the two G cards.  
   - **Split (one in 1–3, one in 4–6):** Moves the right G card to the end (position 6).  
   *Evidence:* Step 6 (both-right case) swapped G42 and G65; Step 2 (split case) moved G65 (position 4) to end.  

**Unresolved Cases:**  
- **K2 (Blue):** Behavior when cards are split or both in left half is untested.  
- **K3 (Green):** Behavior when both cards are in left half or split (other orientation) is untested.  
- **K1 (Red):** While swaps are consistent, the exact mechanism (e.g., left-to-right or right-to-left movement) is not fully clarified.  

**Applicability:**  
Use these rules to rearrange cards toward the goal state by identifying color positions and applying the corresponding key press. Always verify intermediate states to avoid unintended swaps.  

**Citations:**  
- Trajectory H20: Steps 1–6 demonstrate the observed effects for K1, K2, and K3.
