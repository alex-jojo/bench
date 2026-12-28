# Predict Green Split Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rearrange the queue after pressing K3 with a SPLIT case, inspecting green cards, by moving the right green card to the end of the queue.

## Possible Strategies
1. Identify the two green cards in the current queue.  
2. Confirm their positions match the SPLIT case (one in first half, one in second half).  
3. Execute the move operation: relocate the right green card to the end of the queue.  

## Retrieved Lessons
- **key-color-rearrangement-rules**: For K3 (Green) in SPLIT case, move the right green card to the end.  
- **key-color-rearrangement-rules**: Ensure the same key and branch consistently apply the same rule (move for SPLIT).  

## Execution Checklist
- **Locate green cards**: Check positions of green cards in the queue.  
- **Verify SPLIT case**: Confirm one green card is in positions 1–3, the other in 4–6.  
- **Move right green card**: Remove the right green card and insert it at the end of the queue.  

## Cautions
- Assumes the SPLIT case is correctly identified.  
- No action is taken if the case is not SPLIT.  
- Actions that leave the queue unchanged still count as one action.  
- The move operation must be executed as per the defined rules, not swaps.  

Current observations and environment feedback always override this skill.