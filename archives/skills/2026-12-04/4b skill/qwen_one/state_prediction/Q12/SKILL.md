

**Skill: Rearrange Cards by Color Position**  
When pressing a key (K1: B, K2: G, K3: R), identify the two cards of the inspected color. If both are in the **left half (positions 1–3)**, swap them with cards in the left half to move them toward the goal. If split (one in each half), **swap their positions** to balance the queue. If both are in the **right half (positions 4–6)**, swap them with cards in the right half to move them toward the goal. This ensures the two cards of the color are rearranged to align with the target queue's structure.  

**Applicable Rules:**  
- **BOTH_LEFT**: Swap left-half cards to move them toward the goal.  
- **SPLIT**: Swap the two cards to balance their positions.  
- **BOTH_RIGHT**: Swap right-half cards to move them toward the goal.  

**Unresolved Cases:**  
- Trajectories with overlapping color positions (e.g., H01) may require further refinement to ensure consistent movement.  
- Some steps (e.g., H01) show partial movement without full swaps, suggesting additional rules for edge cases.  

**Evidence:**  
- H05 (reward 1): Swapped R cards (BOTH_LEFT) to align with the goal.  
- H07 (reward 1): Swapped B and G cards (SPLIT) to reach the target.  
- H15 (reward 1): Swapped B cards (BOTH_LEFT) to position them correctly.  
- H20 (reward 1): Swapped G and B cards (SPLIT) to achieve the goal.  

This skill leverages color-based rearrangement to systematically approach the target queue.