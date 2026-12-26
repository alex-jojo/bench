---
name: state-prediction-q04-h14
description: |
  **Skill Output:**
---

**Skill Output:**  
The key presses swap the two cards of the assigned color, with effects determined by their initial positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT). Pressing **K1 (R)** swaps R cards when both are in the left half (BOTH_LEFT) or right half (BOTH_RIGHT), while **K3 (B)** swaps B cards similarly. In **SPLIT** cases (one card in each half), the action swaps the two cards of the color, moving them to align with the goal.  

**Supported Rules:**  
1. **Color-Specific Swaps:** Pressing **K1 (R)** swaps R cards; **K3 (B)** swaps B cards.  
2. **Position-Based Rearrangement:**  
   - **BOTH_LEFT/BOTH_RIGHT:** Swap the two cards of the color.  
   - **SPLIT:** Swap the two cards of the color, moving them to align with the goal.  
3. **Unchanged Queues:** A press that leaves the queue unchanged still costs one action.  

**Unresolved Cases:**  
- The exact effect of **SPLIT** for other colors (e.g., G) is untested.  
- The mechanism for moving cards to the goal in **SPLIT** cases (e.g., K1 in step 4) is not fully explained by the evidence.  

**Evidence:**  
- Trajectory **H14** confirms that **K1 (R)** and **K3 (B)** swaps achieve the goal when cards are in the same half (BOTH_LEFT/BOTH_RIGHT).  
- **SPLIT** actions (e.g., K1 in step 4) rearrange cards to align with the goal, suggesting a pattern of moving cards to correct positions.  

**Citations:**  
- Step 1 (K1): R cards in BOTH_LEFT → no change, but other cards swapped.  
- Step 2 (K3): B cards in BOTH_RIGHT → swapped to left half.  
- Step 4 (K1): R cards in SPLIT → swapped to align with goal.
