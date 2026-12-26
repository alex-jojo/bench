

**Skill Output:**  
When pressing a key, swap the two cards of the inspected color with the two cards of the other color. For example:  
- **K1 (B)** swaps with **G**  
- **K2 (G)** swaps with **R**  
- **K3 (R)** swaps with **B**  

This rule applies when the two cards of the inspected color are in the queue. The swap rearranges the two inspected color cards with the two cards of the other color, regardless of their positions. This pattern is supported by trajectories like H01 (K1 swaps B with G), H02 (K2 swaps G with R), and H03 (K3 swaps R with B). However, unresolved cases exist (e.g., H03's first step), where the rule may not fully align due to complex interactions. Always check the queue's state before and after the press to confirm the swap.  

**Supported Rules:**  
1. **Color Swap Rule:** Pressing a key swaps the two cards of its inspected color with the two cards of the other color (as per `inspection_colors`).  
2. **Applicability:** This rule holds for all key presses in the provided trajectories, including successful and failed attempts.  

**Unresolved Cases:**  
- Trajectory H03's first step (K3 swaps R with B) does not fully align with the swap rule, suggesting potential exceptions or additional logic. Further analysis is required.  

**Citations:**  
- H01: K1 (B) swaps with G.  
- H02: K2 (G) swaps with R.  
- H03: K3 (R) swaps with B.