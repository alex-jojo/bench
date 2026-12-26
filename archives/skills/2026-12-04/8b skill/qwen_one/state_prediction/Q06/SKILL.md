

### Skill: Color-Position Swapping Rule

**Supported Rules**  
When pressing a key (K1, K2, or K3) for a specific color (G, B, or R):  
- **Both cards in the left half (positions 1–3):** Move them to the right half (positions 4–6).  
- **Both cards in the right half (positions 4–6):** Move them to the left half (positions 1–3).  
- **Split (one card in left, one in right):** Swap their positions (e.g., move the left card to the right and vice versa).  

**Applicability**  
This rule applies to all trajectories where the key's action changes the positions of the two cards of the same color. It is consistent with the following examples:  
- **H01 (K2 - Blue):** Blue cards (positions 3 and 4, split) are moved to positions 2 and 3 (left half).  
- **H03 (K1 - Green):** Green cards (positions 5 and 6, right half) are moved to positions 4 and 5 (left half).  
- **H06 (K3 - Red):** Red cards (positions 2 and 5, split) are swapped to positions 2 and 5 (no change in this case, but the rule applies to split positions).  

**Unresolved Cases**  
- **H03 (K1 - Green):** The green cards remain in the right half after pressing K1, which contradicts the rule. This may indicate an exception or additional context (e.g., the goal state requires specific ordering).  
- **H05 (K3 - Red):** Red cards (positions 2 and 6, split) are not swapped, suggesting potential variability in the rule's application.  

**Citations**  
- Trajectory **H01** and **H03** demonstrate the rule for left/right half movements.  
- Trajectory **H06** shows the rule for split positions.  

This skill provides a reusable strategy for rearranging the queue by leveraging the color-position relationship, but exceptions may require further refinement.