---
name: state-prediction-q12-h17
description: |
  Provisional Skill: Key Press Effects Based on Card Positioning
---

### Provisional Skill: Key Press Effects Based on Card Positioning

**Rules Observed in Trajectory H17:**
1. **K1 (B) - Split (positions 1 and 4):**  
   - Moves the left card to position 2 and the right card to position 5.  
   *Example:* Initial state `["B87", ...]` → after K1, `["G8", "B87", ...]` (B87 moves to position 2, B79 to position 5).  

2. **K2 (G) - Split (positions 1 and 6):**  
   - Moves the right card (position 6) to position 3.  
   *Example:* `["G8", ..., "G5"]` → after K2, `["G8", ..., "G5"]` (G5 moves to position 3).  

3. **K2 (G) - Both in First Half (positions 1 and 3):**  
   - Moves the left card to position 2 and the right card to position 6.  
   *Example:* `["G8", "G5", ...]` → after K2, `["B87", "G5", ..., "G8"]` (G8 moves to position 2, G5 to position 6).  

4. **K2 (G) - Both in First Half (positions 2 and 3):**  
   - Moves both cards to the front (positions 1 and 2).  
   *Example:* `["R68", "G5", "G8", ...]` → after K2, `["G5", "G8", ...]` (G5 and G8 move to positions 1 and 2).  

5. **K3 (R) - Both in Second Half (positions 5 and 6):**  
   - Moves the left card (position 5) to position 1 and the right card (position 6) to position 5.  
   *Example:* `["R56", "R68"]` → after K3, `["R68", "R56", ...]` (R56 moves to position 1, R68 to position 5).  

**Applicability:**  
These rules apply specifically to the observed cases in trajectory H17. For example, pressing K2 when cards are split (positions 1 and 6) consistently moves the right card to position 3. However, **untested possibilities** exist, such as how K1 or K3 behave in other configurations (e.g., both cards in the second half for K1). The evidence **rules out** alternative effects for the cases explicitly observed (e.g., K2 does not swap cards when both are in the second half).  

**Unresolved Cases:**  
- How K1 or K3 behave when cards are in the second half (e.g., K1 with both B cards in positions 4–6).  
- Whether the same rule applies across different instances (e.g., K2’s effect when split may vary in other trajectories).  

**Citation:**  
Trajectory H17 demonstrates these effects, but further testing is required to generalize.
