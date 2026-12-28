# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with the BOTH_RIGHT case, applying color-position rules to determine if the press rearranges the queue or leaves it unchanged.

## Possible Strategies
1. Map K2 to its inspection color (R).  
2. Locate both R cards in the current queue.  
3. Verify their positions match the BOTH_RIGHT case requirement (positions 4–6).  
4. Apply the rearrangement rule: if both R cards are already in positions 4–6, the press has no effect.  
5. Output the resulting queue state.

## Retrieved Lessons
- **color-position-queue-rearrangement**: Color-position mapping and case-specific rules.  
- **key-press-queue-rearrangement-color-position**: Case-specific rules for K2 (R).  
- **state-prediction-q08-h15**: K2's BOTH_RIGHT case leaves the queue unchanged.  
- **state-prediction-q08-h20**: BOTH_RIGHT case for K2 (R) results in no change if cards are already in the correct positions.

## Execution Checklist
- **Current queue**: G47, G18, B8, R87, R96, B59.  
- **K2 color**: R.  
- **Case**: BOTH_RIGHT (positions 4–6).  
- **R card positions**: R87 (position 4), R96 (position 5).  
- **Action**: Press K2 with BOTH_RIGHT case.  
- **Result**: Queue remains unchanged.  

## Cautions
- Assumes the current queue configuration is accurate.  
- If cards are already in the correct positions (BOTH_RIGHT for K2), the press has no effect.  
- Always verify the queue state after the press using environment feedback.  
- If the queue changes unexpectedly, recheck the color-position mapping and case rules.  

Current observations and environment feedback always override this skill.