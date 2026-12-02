# Predict Queue After K2 Press (Split R Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (Red) when the two R cards are in a split position state (one in each half).

## Possible Strategies
1. Identify the two R cards in the current queue
2. Confirm the split positional state (one in first half, one in second half)
3. Apply the split rearrangement rule: swap R cards between halves
4. Predict the resulting queue configuration

## Retrieved Lessons
- **Color-Position Rearrangement Rules**: For split states, the left card moves to the right half and the right card moves to the left half (positions 2 and 5 as observed in trajectory H13).
- **K2 Specific Behavior**: Pressing K2 when R cards are split results in swapping their positions between halves.
- **Action Cost**: One action is consumed regardless of queue change.

## Execution Checklist
1. **Identify R cards**: Locate both R cards in the current queue.  
   - Current queue: R47 (pos1), R62 (pos4)
2. **Confirm split state**: Verify one R card is in positions 1-3 (left half), the other in 4-6 (right half).  
   - R47 in pos1 (left), R62 in pos4 (right) → SPLIT
3. **Apply split rule**: Swap R cards between halves.  
   - Move R47 (pos1) to right half (pos2)  
   - Move R62 (pos4) to left half (pos5)  
4. **Predict new queue**:  
   - New positions: R47 → pos2, R62 → pos5  
   - Final queue: [G50, R47, G67, B53, R62, B54]

## Cautions
- Assumes consistent behavior for K2/R split cases (as observed in trajectory H13).  
- Requires valid split position verification before applying swaps.  
- Action cost is applied even if the queue appears unchanged (e.g., if cards were already in target positions).  

Current observations and environment feedback always override this skill.