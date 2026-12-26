---
name: state-prediction-q02-h11
description: |
  Skill Output
---

### Skill Output

**Provisional Skill:**  
Pressing a key for a color swaps the two cards of that color with the first two cards in the queue if they are in the back half (positions 4–6), moving them to the left half (positions 1–3). If both cards are in the left half (positions 1–3), they are swapped with the first two cards in the right half (positions 4–6), moving them to the right. If one card is in the left and one in the right, they are swapped with adjacent cards to balance their positions.  

**Supported Rules:**  
1. **Color Inspection Mapping:**  
   - `K1` (blue) swaps blue cards with the first two cards in the queue if they are in the back half.  
   - `K2` (green) swaps green cards with the first two cards in the queue if they are in the back half.  
   - `K3` (red) swaps red cards with the first two cards in the queue if they are in the back half.  

2. **Position-Based Rearrangement:**  
   - If both cards are in the back half (`BOTH_RIGHT`), they are moved to the left half.  
   - If both cards are in the left half (`BOTH_LEFT`), they are moved to the right half.  
   - If cards are split (`SPLIT`), they are swapped with adjacent cards to balance positions.  

**Unresolved Cases:**  
- The effect of pressing a key when cards are split (`SPLIT`) is not fully clarified by the trajectory. For example, in the first step, `K1` (blue) swaps cards from positions 4 and 6 to 3 and 5, which is a `SPLIT` scenario. The exact mechanism of this swap is not explicitly defined by the rules.  
- The trajectory does not provide enough data to confirm whether the key press for `K3` (red) in step 3 (positions 2 and 3) is a `BOTH_LEFT` or `SPLIT` case.  

**Evidence from Trajectory H11:**  
- **Step 1 (K1):** Blue cards (positions 4 and 6) → swapped with first two cards, resulting in one in the left half (position 3) and one in the back (position 5).  
- **Step 2 (K3):** Red cards (positions 1 and 2) → swapped with first card (position 1), resulting in red cards at positions 2 and 3.  
- **Step 3 (K3):** Red cards (positions 2 and 3) → swapped with first card (position 1), resulting in red cards at positions 1 and 3.  
- **Step 4 (K2):** Green cards (positions 4 and 6) → swapped with first card (position 1), resulting in green cards at positions 5 and 6.  

**Conclusion:**  
The key presses for each color swap the two cards of that color with the first two cards in the queue if they are in the back half. If cards are in the left half, they are moved to the right. Split cases involve swapping with adjacent cards to balance positions. The exact mechanics of `SPLIT` scenarios remain untested and require further evidence.
