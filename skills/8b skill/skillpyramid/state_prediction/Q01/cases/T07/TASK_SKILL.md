# Rearrangement for K1 (Red) - BOTH_LEFT Case  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Apply the standardized rearrangement rule for K1 (Red) when both cards are in the left half (positions 1-3) to predict the queue state after pressing K1.  

## Possible Strategies  
1. Confirm the inspected color is **R** (Red) for K1.  
2. Verify the position case is **BOTH_LEFT** (both R cards in positions 1-3).  
3. Execute the rule: **Swap the two R cards** in place.  

## Retrieved Lessons  
- **rearrangement-rules-for-keys-k1-k2-k3**: For K1 in BOTH_LEFT, swap the two R cards. This rule consolidates patterns from tested trajectories (e.g., H01, H02).  

## Execution Checklist  
- **Input Validation**:  
  - Inspected color must be **R** (confirmed by `inspection_colors["K1"] = "R"`).  
  - Both R cards must occupy positions 1-3 (BOTH_LEFT).  
- **Action Execution**:  
  - **Swap** the two R cards in the queue.  
  - Leave other cards in their original order.  
- **Output**:  
  - Modified queue with swapped R cards.  

## Cautions  
- Assumes rule consistency for K1 in BOTH_LEFT cases.  
- No action is taken if the position case does not match (e.g., SPLIT or BOTH_RIGHT).  
- Verify the queue state matches the expected swap after execution.  

Current observations and environment feedback always override this skill.