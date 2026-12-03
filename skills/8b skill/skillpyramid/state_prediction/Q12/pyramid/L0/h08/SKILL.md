---
name: state-prediction-q12-h08
description: |
  Skill: Color-Specific Rearrangement Rule
---

### Skill: Color-Specific Rearrangement Rule

**Rule:**  
When pressing a key for a color, move the two cards of that color to the left. If the cards are split (one in each half of the queue), move the **right card to the right**. If both cards are in the same half, move them to the left.  

**Applicability:**  
- **Split Case (BOTH_LEFT or BOTH_RIGHT):** For K1 (B), K2 (G), and K3 (R), pressing the key moves the **right card to the right** when cards are split.  
- **Same Half Case:** If both cards are in the first half (positions 1–3) or second half (positions 4–6), pressing the key moves them **leftward**.  

**Unresolved Cases:**  
- **Unsplit but non-adjacent cards:** If both cards are in the same half but not adjacent (e.g., positions 1 and 3), the exact movement logic is not fully determined.  
- **Edge Cases:** If a card is already at the far left/right, the rule’s effect may depend on the system’s internal mechanics.  

**Evidence from Trajectory H08:**  
- **K3 (R):** Split cards (positions 1 and 4) → R29 (right card) moved to position 6.  
- **K2 (G):** Both cards in second half (positions 4 and 6) → G33 moved to position 1.  
- **K1 (B):** Split cards (positions 3 and 5) → B61 (right card) moved to position 4.  

**Note:** This rule is consistent with the observed steps but does not guarantee success in all scenarios. Alternative explanations (e.g., swapping or random movement) remain possible.
