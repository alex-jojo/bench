# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with R inspection and BOTH_RIGHT position case, applying standardized rearrangement rules.

## Possible Strategies
1. Identify the two red (R) cards in the current queue.  
2. Verify their positions match the BOTH_RIGHT case (both in positions 4–6).  
3. Apply the rearrangement rule for K3 and BOTH_RIGHT: swap the two red cards in the second half.  
4. Generate the new queue state after the swap.  

## Retrieved Lessons
- **card-rearrangement-based-on-branch**: Use position case (BOTH_RIGHT) and key color (R) to determine rearrangement logic.  
- **state-prediction-q06-h12**: For K3 and BOTH_RIGHT, swap the two red cards in the second half.  
- **state-prediction-q06-h15**: Apply standardized card rearrangement logic for key-color-branch combinations.  

## Execution Checklist
- **Locate R cards**: Identify both red cards in the current queue.  
- **Verify position case**: Confirm both red cards are in positions 4–6 (BOTH_RIGHT).  
- **Apply swap rule**: Swap the two red cards in the second half (positions 4 and 5).  
- **Generate new queue**: Rearrange the queue by swapping the red cards.  

## Cautions
- Ensure the current queue meets BOTH_RIGHT criteria before applying rules.  
- Avoid assuming changes if cards are already in correct positions.  
- The same rearrangement rule applies for identical key-color-branch combinations.  

Current observations and environment feedback always override this skill.