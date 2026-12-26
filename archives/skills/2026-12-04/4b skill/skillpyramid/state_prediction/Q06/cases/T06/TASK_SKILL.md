# Predict K3 Split Queue

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with a SPLIT case, rearranging red cards based on their positions.

## Possible Strategies
1. Identify the two red cards in the current queue.  
2. Determine their positions: one in the left half (positions 1–3), one in the right half (positions 4–6).  
3. Swap the red cards to each other's halves (left ↔ right).  
4. Output the resulting queue.

## Retrieved Lessons
- **key-color-position-rearrangement**: Rearrange cards based on color and positional state (SPLIT → swap to each other's halves).  
- **state-prediction-q06-h08**: For SPLIT, move the second half card to the end and swap the first half card to the right half.  
- **state-prediction-q06-h07**: K3 (R) swaps red cards in SPLIT cases to align them in the same half.

## Execution Checklist
1. **Identify red cards**: Locate both red cards in the current queue.  
   - Current queue: `G97 R73 G27 B92 R93 B58` → Red cards at positions 2 (R73) and 5 (R93).  
2. **Verify positional state**: Confirm one red card is in the left half (position 2), the other in the right half (position 5).  
3. **Apply rearrangement rule**: Swap the red cards to each other's halves.  
   - R73 (left) → right half (position 4).  
   - R93 (right) → left half (position 3).  
4. **Output the new queue**:  
   - Final queue: `G97 G27 R93 B92 R73 B58`.

## Cautions
- The exact rearrangement depends on the predefined rule for K3 and SPLIT.  
- Ensure consistency in applying the rule across all steps.  
- The budget constraint (1 action) limits further presses after this prediction.  
- If the goal state is not reached, the task ends with reward 0.