# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with color R and case BOTH_RIGHT, applying color-position mapping and case-based rearrangement rules.

## Possible Strategies
1. Identify the two R cards in the current queue.  
2. Confirm their positions match the BOTH_RIGHT case (positions 4–6).  
3. Apply the rearrangement rule for K3's color and case: move both R cards to the right half (positions 5–6).  
4. Swap the left R card (position 4) with the card in position 5 (B91) to finalize the queue.  

## Retrieved Lessons
- **BOTH_RIGHT Rule**: Move both cards of the key's color to the right half (positions 5–6).  
- **Color-Position Mapping**: K3 (R) swaps cards based on their initial positions relative to the key's color.  
- **Case Consistency**: The same key and case (BOTH_RIGHT) always use the same rearrangement rule.  

## Execution Checklist
- **Step 1**: Identify R cards in the current queue.  
  - Current queue: R56 (position 4), R26 (position 6).  
- **Step 2**: Confirm positions match BOTH_RIGHT (positions 4–6).  
- **Step 3**: Swap R56 (position 4) with B91 (position 5) to move R56 to position 5.  
- **Step 4**: R26 remains in position 6.  

## Cautions
- Ensure consistent application of case rules for same key/case combinations.  
- Verify color-position alignment before rearrangement.  
- If the queue remains unchanged (e.g., edge cases), the action still costs one budget.  

Current observations and environment feedback always override this skill.