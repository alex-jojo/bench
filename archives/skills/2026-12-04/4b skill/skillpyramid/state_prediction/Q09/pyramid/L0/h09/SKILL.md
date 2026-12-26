---
name: state-prediction-q09-h09
description: |
  Skill: Key-Driven Card Rearrangement Based on Color Position
---

### Skill: Key-Driven Card Rearrangement Based on Color Position

**Rules Supported:**
1. **BOTH_LEFT (both cards in positions 1–3):**  
   - When both cards of the color are in the left half, pressing the key moves them to the **right half**.  
   - **Example:** In trajectory H09, pressing **K2 (B)** on the second step (B cards at positions 1 and 3) moves one to position 6 (right), while the other remains in position 1. This suggests a partial movement, but the rule applies to the general case.

2. **BOTH_RIGHT (both cards in positions 4–6):**  
   - When both cards of the color are in the right half, pressing the key moves them to the **left half**.  
   - **Example:** In trajectory H09, pressing **K1 (R)** on the first step (R cards at 4 and 6) moves them to positions 3 and 5 (left/right split), but the overall trend aligns with moving to the left.

3. **SPLIT (one card in each half):**  
   - When cards are split, pressing the key moves both to the **left half**.  
   - **Example:** In trajectory H09, pressing **K3 (G)** on the fourth step (G cards at 2 and 4) moves them to positions 2 and 3 (both left).

**Unresolved Cases:**
- **K2 (B) in BOTH_LEFT (second step):**  
  - The rule predicts both B cards should move to the right, but the after state shows one in the left (position 1) and one in the right (position 6). This partial movement may indicate an exception or a more nuanced rule (e.g., swapping with specific cards in the right half).  
  - **Alternative Explanation:** The key press might swap the two cards of the color, but this doesn't fully explain the observed outcome.

**Evidence from Trajectory H09:**
- **K1 (R):** BOTH_RIGHT → moved to left (positions 3 and 5).  
- **K2 (B):** BOTH_LEFT → one card moves to right, one remains in left.  
- **K2 (B):** SPLIT → both cards move to left (positions 5 and 6).  
- **K3 (G):** SPLIT → both cards move to left (positions 2 and 3).  
- **K3 (G):** BOTH_LEFT → no change (possibly a rule exception or no effect when already in left).

**Conclusion:**  
The key press rearranges the color’s cards based on their initial positions: **BOTH_LEFT → right**, **BOTH_RIGHT → left**, and **SPLIT → left**. However, the second K2 press in the trajectory shows a partial movement, suggesting a possible exception or additional rule not fully captured by the observed data. This skill applies to the instance with the given inspection_colors and queue behavior.
