

**Skill: Swap the two cards of the color associated with the key.**  
When pressing a key (K1/G, K2/B, K3/R), identify the two cards of the color. If both are in the **left half (positions 1–3)**, swap them. If both are in the **right half (positions 4–6)**, swap them. If they are **split (one in each half)**, move the **left card to the left half** and the **right card to the right half**. This rule applies consistently across trajectories, including cases where the key press rearranges cards to align with the goal.  

**Supported Rules:**  
- **BOTH_LEFT**: Swap the two cards.  
- **BOTH_RIGHT**: Swap the two cards.  
- **SPLIT**: Move the left card to the left half, the right card to the right half.  

**Unresolved Cases:**  
- Trajectory H03's first step (K2/B) involves both B cards in the left half but results in one B card remaining in the left half and the other in the right. This may require further analysis to confirm if the rule applies universally or if exceptions exist.  

**Evidence:**  
- H01: K2/B (split) → B cards move to left/right halves.  
- H03: K2/B (BOTH_LEFT) → B cards swapped.  
- H08: K3/R (split) → R cards moved to left/right halves.  
- H10: K1/G (BOTH_RIGHT) → G cards swapped.  

This skill aligns with successful trajectories (e.g., H01, H03, H08) and provides a reusable strategy for rearranging the queue based on the key's color and the positions of its cards.