# Predict K3 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with a split color R case by applying position-based rearrangement rules for the Red color.

## Possible Strategies
1. Identify the positions of both Red cards in the current queue
2. Confirm the split case (one card in left half, one in right half)
3. Apply the specific rearrangement rule for K3 split case
4. Generate the next_state by reordering the source positions according to the rule

## Retrieved Lessons
- For K3 (Red) split case, the rearrangement rule is to move the left Red card to position 1 while keeping the right Red card in its original position (based on observed patterns in state-prediction-q02-h08 and state-prediction-q02-h10)
- The queue must maintain six distinct cards with positional indices 1-6
- Actions that leave the queue unchanged still consume one action

## Execution Checklist
1. **Identify R positions**: Current queue has R34 (position 2) and R23 (position 6)
2. **Confirm split case**: One R in left half (position 2), one in right half (position 6)
3. **Apply rule**: Move left R (position 2) to position 1, keep right R (position 6) unchanged
4. **Generate next_state**: 
   - Position 1: R34 (from position 2)
   - Position 2: G32 (original position 1)
   - Position 3: G16 (original position 3)
   - Position 4: B69 (original position 4)
   - Position 5: B46 (original position 5)
   - Position 6: R23 (original position 6)

## Cautions
- Assumes consistent behavior for K3 split case based on observed patterns
- Requires accurate identification of card positions
- No effect if the queue is already in the target state
Current observations and environment feedback always override this skill.