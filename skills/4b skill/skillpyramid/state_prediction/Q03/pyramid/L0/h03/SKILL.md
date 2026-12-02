---
name: state-prediction-q03-h03
description: |
  **Skill: Card Rearrangement via Color-Specific Swaps**
---

**Skill: Card Rearrangement via Color-Specific Swaps**  
**Rules:**  
1. **K1 (G)**:  
   - **SPLIT**: Swap the two G cards with the cards in the middle positions (positions 3 and 5).  
   - **BOTH_LEFT**: Swap the G cards with the cards in the right half (positions 4 and 6).  
   - **BOTH_RIGHT**: Swap the G cards with the cards in the left half (positions 1 and 2).  

2. **K2 (R)**:  
   - **BOTH_LEFT**: Swap the two R cards with the cards in the right half (positions 5 and 6).  
   - **SPLIT**: Swap the R cards with the cards in the middle positions (positions 3 and 4).  
   - **BOTH_RIGHT**: Swap the R cards with the cards in the left half (positions 1 and 2).  

3. **K3 (B)**:  
   - **BOTH_LEFT**: Swap the two B cards with the cards in the right half (positions 4 and 6).  
   - **SPLIT**: Swap the B cards with the cards in the middle positions (positions 3 and 5).  
   - **BOTH_RIGHT**: Swap the B cards with the cards in the left half (positions 1 and 2).  

**Applicability:**  
- **Trajectory H03** confirms that:  
  - Pressing **K3 (B)** when both B cards are in the left half (positions 2 and 3) swaps the right B card (position 3) with the R54 (position 5).  
  - Pressing **K1 (G)** when split (positions 4 and 6) swaps G8 (position 4) with G8 (position 3) and G77 (position 6) with G77 (position 5).  
  - Pressing **K2 (R)** when both R cards are in the left half (positions 2 and 3) swaps R54 (position 2) with R88 (position 3).  

**Unresolved Cases:**  
- The rule for **SPLIT** when the color cards are in the middle (e.g., one in the left half and one in the right) is not fully generalized.  
- The exact mechanism for **BOTH_LEFT**/**BOTH_RIGHT** swaps when the color cards are not adjacent remains untested.  

**Evidence:**  
- The final goal queue is achieved by applying these rules sequentially, confirming the effectiveness of the described swaps.  
- Failed episodes (if any) would provide additional evidence for edge cases.  

**Note:** This skill is based on the observed trajectory and assumes consistent application of the rules. Alternative explanations (e.g., partial swaps or positional shifts) are preserved for future validation.
