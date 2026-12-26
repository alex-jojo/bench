# Predict G Card Rearrangement on Right Half

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To predict the queue state after pressing K2 (color G) with BOTH_RIGHT case, assuming the G cards are in the right half of the queue.

## Possible Strategies
1. Identify the two G cards in the right half (positions 4–6).  
2. Swap their positions according to the rule for BOTH_RIGHT case.  
3. Return the updated queue.

## Retrieved Lessons
- **Color-driven card rearrangement**: When pressing K2 (G) with BOTH_RIGHT, the two G cards are swapped to the left half, preserving their order.  
- **State-prediction-q11-h10**: Confirms that G cards in the right half are moved to the left half, maintaining their relative positions.  

## Execution Checklist
- **Current queue**: B82, R68, B29, R78, G36, G54.  
- **Identify G cards**: G36 (position 5), G54 (position 6).  
- **Apply BOTH_RIGHT rule**: Move G36 to position 3, G54 to position 4.  
- **Update queue**: B82, R68, G36, G54, B29, R78.  

## Cautions
- Assumes the G cards are both in the right half. If the case is incorrect, the rearrangement rule may not apply.  
- The rule preserves the order of G cards when moving them to the left half.  
- The final queue must match the target state or be determined as unattainable within the budget.  

Current observations and environment feedback always override this skill.