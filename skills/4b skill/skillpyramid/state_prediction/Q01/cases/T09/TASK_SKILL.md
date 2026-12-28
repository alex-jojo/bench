# Key-Color Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after applying key-color rearrangement rules for K3 with inspected color G and case BOTH_RIGHT.

## Possible Strategies
1. Identify the inspected color (G for K3).  
2. Locate both G cards in the queue: G12 (position 4) and G58 (position 6).  
3. Determine the positional case: BOTH_RIGHT (both in positions 4–6).  
4. Apply the rule for K3 and BOTH_RIGHT: swap the two G cards.  
5. Execute the swap and output the modified queue.  

## Retrieved Lessons
- **key-color-rearrangement-rules**:  
  - For K3 (G) with BOTH_RIGHT: swap the two G cards.  
  - Verify that the action aligns with the inspected color and case.  

## Execution Checklist
- **Check**: Inspected color is G (from K3).  
- **Check**: Both G cards are in positions 4–6 (G12 at 4, G58 at 6).  
- **Determine**: Case is BOTH_RIGHT.  
- **Action**: Swap G12 (position 4) and G58 (position 6).  
- **Output**: Modified queue: [B34, B66, R64, G58, R53, G12].  

## Cautions
- Rule effects depend on queue state; verify color positions before applying actions.  
- Case determination must match current queue configuration.  
- Actions that leave the queue unchanged still count as one action.  
- The same key and branch always use the same rule (swap/move) as defined.  

Current observations and environment feedback always override this skill.