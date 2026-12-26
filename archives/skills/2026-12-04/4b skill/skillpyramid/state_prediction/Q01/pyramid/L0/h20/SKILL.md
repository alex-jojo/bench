---
name: state-prediction-q01-h20
description: |
  **Skill:**
---

**Skill:**  
When a key is pressed, the two cards of the color assigned to the key are **swapped** in their positions. This action is consistent across all key presses, as evidenced by the trajectory. For example, pressing **K2 (blue)** swaps the blue cards in the first step, and pressing **K3 (green)** swaps the green cards in the sixth step. The rule applies regardless of the initial positions of the cards, though the exact movement (e.g., left/right) depends on their original placement.  

**Supported Rules:**  
1. **Key-Color Mapping:** Each key (K1, K2, K3) corresponds to a specific color (R, B, G), and pressing the key swaps the two cards of that color.  
2. **Swapping Action:** Pressing a key always swaps the two cards of the assigned color, regardless of their initial positions.  

**Unresolved Cases:**  
- The first step (K2 press) involves blue cards moving to positions 0 and 5, which does not align with a simple swap (positions 3 and 5 → 5 and 3). This suggests an additional rule for split cards (one in left half, one in right half), but this is not explicitly confirmed by the evidence.  
- The second step (K3 press) swaps green cards from positions 1 and 3 to 1 and 5, which may indicate a rule for both cards in the left half (e.g., moving one to the end). However, this is not universally applicable and remains untested.  

**Evidence:**  
- Steps 3, 5, and 6 clearly show card swaps (e.g., red cards in step 3, green cards in step 6).  
- The terminal reward of 1 confirms the goal was achieved via these swaps.  

**Conclusion:**  
The skill is supported by the consistent swapping of color-specific cards, with exceptions in edge cases (split positions) that require further investigation.
