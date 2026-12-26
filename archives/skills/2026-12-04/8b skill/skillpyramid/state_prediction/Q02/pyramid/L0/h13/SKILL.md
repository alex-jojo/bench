---
name: state-prediction-q02-h13
description: |
  Skill: Color-Specific Swap Rules with Positional Context
---

### Skill: Color-Specific Swap Rules with Positional Context

**Supported Rules:**
1. **Split Case (One Card in Each Half):**  
   - **K3 (R):** Swaps the rightmost R card with the adjacent card to its right (moving it toward the end of the queue).  
   - **K2 (G):** Swaps the rightmost G card with the adjacent card to its right (moving it toward the end of the queue).  
   *Example:* In trajectory H13, pressing K3 (R) when R cards are split (positions 1 and 4) moves R30 from position 4 to 6. Pressing K2 (G) when G cards are split (positions 2 and 6) moves G98 from position 6 to 3.

2. **Both in Same Half (LEFT or RIGHT):**  
   - **K2 (G):** Swaps the two G cards if both are in the left half (positions 1–3) or right half (positions 4–6).  
   *Example:* In step 4 of H13, pressing K2 (G) when G cards are in positions 2 and 3 (LEFT) swaps them to positions 2 and 6.

**Applicability:**  
- These rules apply to the observed cases in trajectory H13.  
- **Untested Possibilities:**  
  - If both cards of a color are in the same half but not adjacent, the action might involve additional swaps or reordering.  
  - If the queue has overlapping card positions or other configurations (e.g., three cards of the same color), the rules may not hold.  

**Evidence:**  
- Trajectory H13 shows that split cases (e.g., R in positions 1 and 4) trigger movement toward the end, while same-half cases (e.g., G in positions 2 and 3) trigger swaps.  
- The terminal reward of 0 indicates the sequence failed to reach the goal, but individual steps (e.g., K3 swaps) were effective in rearranging cards.  

**Unresolved Cases:**  
- The exact mechanism for moving cards in split cases (e.g., why R30 moves to position 6 in step 1) remains unclear.  
- Other color configurations (e.g., K1: B) are not tested in this trajectory.  

**Citation:**  
- Trajectory H13 (steps 1–6) provides evidence for the observed rules.
