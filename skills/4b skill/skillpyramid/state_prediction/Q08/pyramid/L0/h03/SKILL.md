---
name: state-prediction-q08-h03
description: |
  **Skill Output:**
---

**Skill Output:**  
When a key is pressed, the two cards of its assigned color are swapped if they are in different halves (SPLIT), and their positions are rearranged to ensure both are in the same half (BOTH_LEFT or BOTH_RIGHT) if they are initially in the same half. This rule applies consistently for each key (K1: G, K2: R, K3: B).  

**Supported Rules:**  
1. **SPLIT Case:** If both cards of the key's color are in different halves, they are swapped to move one to the left and one to the right.  
   - Example: K1 (G) swaps G7 (position 4) and G60 (position 5) to positions 1 and 5.  
   - Example: K3 (B) swaps B56 (position 2) and B90 (position 6) to positions 1 and 3.  

2. **BOTH_LEFT/BOTH_RIGHT Case:** If both cards are in the same half, they are rearranged to maintain their positions within that half.  
   - Example: K3 (B) leaves B90 (position 1) and B56 (position 3) unchanged when both are in the left half.  

**Unresolved Cases:**  
- The rule for BOTH_LEFT/BOTH_RIGHT is not fully clarified. In some steps, cards remain in their original positions (e.g., K3 (B) in step 3), suggesting no action, but this may depend on the key's specific behavior.  
- The effect of pressing K2 (R) is not fully explained in the provided steps.  

**Citations:**  
- Trajectory ID: H03, Steps 1, 2, 3, 4, 5, 6, 7, 8.  
- Observations: Key presses consistently swap SPLIT cards and maintain positions for BOTH_LEFT/BOTH_RIGHT cards.  

**Note:** The skill assumes consistent behavior for each key, but unresolved cases may require further evidence.
