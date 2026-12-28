# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with a BOTH_RIGHT case, applying color-specific rearrangement rules based on the inspection_colors map.

## Possible Strategies
1. Identify the two blue cards (B) in the current queue.  
2. Confirm the case is BOTH_RIGHT (both cards in positions 4–6).  
3. Apply the rearrangement rule for K2 (blue) in BOTH_RIGHT case: swap the two blue cards in the second half.  
4. Generate the new queue state by swapping the blue cards in positions 4 and 6.  

## Retrieved Lessons
- **card-rearrangement-based-on-branch**: Use position case (BOTH_RIGHT) and color (blue) to determine rearrangement logic.  
- **state-prediction-q06-h12**: For K2 (blue) in BOTH_RIGHT case, swap the two blue cards in the second half.  
- **state-prediction-q06-h10**: Validate that the rearrangement maintains 6 distinct cards and aligns with the inspection_colors map.  

## Execution Checklist
- **Current queue**: [R71, G58, G46, B93, R40, B70]  
- **Key pressed**: K2 (color: blue)  
- **Case**: BOTH_RIGHT (both blue cards in positions 4–6)  
- **Action**: Swap blue cards in positions 4 and 6.  
- **Resulting queue**: [R71, G58, G46, B70, R40, B93]  

## Cautions
- Assumes consistent rule application for same key/branch combinations.  
- Verifies color matches inspection_colors map (K2: blue).  
- Ensures the queue remains valid (6 distinct cards, no duplicates).  
- Current observations and environment feedback always override this skill.