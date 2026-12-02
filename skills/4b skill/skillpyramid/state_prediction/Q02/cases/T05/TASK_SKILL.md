# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color R) with a SPLIT case, rearranging the two R cards based on their initial positions.

## Possible Strategies
1. Identify the two R cards in the current queue.  
2. Check their positions to determine if they are in a SPLIT case (one in left half, one in right half).  
3. Apply the SPLIT rule: swap the R cards to balance their positions across the halves (positions 3 and 4).  
4. Output the rearranged queue.

## Retrieved Lessons
- **Key-Color Position-Based Rearrangement**: Rearrange two cards of the inspected color (R) based on their positions. SPLIT case requires balancing their positions.  
- **State-Prediction-Q02-H03**: SPLIT case for K3 involves swapping R cards to middle positions (3 and 4).  

## Execution Checklist
- **Locate R cards**: Identify both R cards in the current queue.  
- **Check positions**: Confirm one R card is in positions 1–3 (left half), and the other is in positions 4–6 (right half).  
- **Apply SPLIT rule**: Swap the R cards to positions 3 and 4 to balance their placement.  
- **Output new queue**: Replace the R cards in positions 3 and 4, ensuring the queue reflects the rearrangement.  

## Cautions
- Ensure the case is explicitly SPLIT before applying the rule.  
- Verify that the R cards are correctly identified and not confused with other colors.  
- Confirm that the action costs one action, even if the queue remains unchanged (though in this case, it does change).  
- If the SPLIT rule is unclear, prioritize balancing the R cards across the halves.  

Current observations and environment feedback always override this skill.