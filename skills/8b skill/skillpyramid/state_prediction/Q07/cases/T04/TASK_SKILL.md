# Predict K2 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when the color R cards are in a split case (one in left half, one in right half).

## Possible Strategies
1. Identify the positions of both R cards in the current queue.
2. Confirm the split case (one R in left half, one in right half).
3. Apply the K2 split case rule using the card-halves-rearrangement operation.

## Retrieved Lessons
- **card-halves-rearrangement**: Move the right half card to the left half (position 3) and the left half card to the right half (position 4) for split cases.
- **state-prediction-q07-h10**: K2 split case uses the shared card-halves-rearrangement operation.
- **state-prediction-q07-h07**: K2 split case moves left R to position 4 and right R to position 3.

## Execution Checklist
1. **Identify R Cards**: 
   - Current queue: B90 (1), B77 (2), R83 (3), G36 (4), R15 (5), G38 (6)
   - R cards at positions 3 (left half) and 5 (right half) → split case confirmed.
2. **Execute Rearrangement**:
   - Move right half R (position 5) to position 3.
   - Move left half R (position 3) to position 4.
3. **Form New Queue**:
   - New positions: B90 (1), B77 (2), R15 (3), R83 (4), G36 (5), G38 (6).

## Cautions
- Assumes accurate detection of split case (one R in each half).
- If position analysis is incorrect, the rearrangement may fail.
- No action is taken if the split case is not confirmed.