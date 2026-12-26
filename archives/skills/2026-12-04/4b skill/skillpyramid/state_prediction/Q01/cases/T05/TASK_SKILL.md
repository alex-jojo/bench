# Color-Specific Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) by applying color-specific rearrangement rules based on the case configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the color assigned to the key press (K1: R, K2: B, K3: G).  
2. Locate both instances of that color in the queue.  
3. Determine the positional case (BOTH_LEFT, BOTH_RIGHT, or SPLIT) based on their positions.  
4. Apply the case-specific rearrangement rule:  
   - **BOTH_LEFT**: Swap the two cards.  
   - **BOTH_RIGHT**: Swap the two cards.  
   - **SPLIT**: Swap the two cards between the halves (left and right).  
5. Execute the rearrangement, ensuring the same rule applies consistently for the same key and case.  

## Retrieved Lessons
- **color-specific-position-based-rearrangement-framework**: Case-based rearrangement logic (BOTH_LEFT/BOTH_RIGHT/SPLIT).  
- **state-prediction-q01-h08**: SPLIT case requires swapping cards between halves.  
- **state-prediction-q01-h12**: Key presses universally swap color pairs regardless of position.  

## Execution Checklist
- **Identify color**: Confirm the key (K1) is assigned to red (R).  
- **Locate cards**: Find both R cards in the queue.  
- **Determine case**: Check if the R cards are split (one in each half).  
- **Apply rule**: Swap the two R cards between the halves.  
- **Verify**: Ensure the queue reflects the swapped positions.  

## Cautions
- The same key and case (e.g., SPLIT) must use the same rearrangement rule.  
- Swapping occurs regardless of initial positions, but the case determines the exact mechanism.  
- If the queue remains unchanged, the action still costs one budget.  
- Always verify the final queue matches the predicted state after rearrangement.  

Current observations and environment feedback always override this skill.