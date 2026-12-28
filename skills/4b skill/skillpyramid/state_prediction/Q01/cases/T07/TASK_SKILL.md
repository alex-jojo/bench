# Key-Color Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with inspected color R and BOTH_LEFT case, ensuring consistent application of swap rules for left-half cards.

## Possible Strategies
1. Confirm inspected color matches K1's color (R).  
2. Locate both R cards in positions 1–3 (BOTH_LEFT case).  
3. Apply swap rule: exchange the two R cards' positions.  

## Retrieved Lessons
- **key-color-rearrangement-rules**: Swap cards when both are in left half (BOTH_LEFT).  
- **Consistency**: Rules apply to all valid queue configurations, including edge cases.  

## Execution Checklist
- **State Check**: Verify inspected color is R (K1).  
- **Position Check**: Confirm both R cards are in positions 1–3.  
- **Action**: Swap the two R cards (R1 and R94) in the queue.  
- **Validation**: Ensure the queue reflects the swapped positions.  

## Cautions
- No executable commands are available due to empty action_space.  
- Assumes rule table consistency; overrides any prior queue state modifications.  
- Current observations and environment feedback always override this skill.