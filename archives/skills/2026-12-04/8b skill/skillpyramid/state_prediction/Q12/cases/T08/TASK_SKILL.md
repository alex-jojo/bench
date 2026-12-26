# Predict K3 Split R Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when the color R is in a split position case (one card in each half).

## Possible Strategies
1. Identify the positions of both R cards in the current queue.
2. Apply the split case rule for K3 (R) to determine card movement.
3. Predict the resulting queue configuration after the press.

## Retrieved Lessons
- **K3 (Red) - SPLIT Case Rule**: When R cards are split (one in each half), the left R card is moved to the front (position 1). This is based on observed behavior in state-prediction-q12-h03 where the left R card was moved to position 1 during a split case.

## Execution Checklist
1. **Identify R Card Positions**: Current queue has R cards at positions 3 (R50) and 5 (R45).
2. **Apply Split Case Rule**: Move the left R card (R50 at position 3) to the front (position 1).
3. **Update Queue**: After moving R50 to position 1, the queue becomes:
   - Position 1: R50
   - Position 2: B98
   - Position 3: G93 (original position 1)
   - Position 4: B5
   - Position 5: R45
   - Position 6: G15

## Cautions
- Assumes the split case rule for K3 (R) applies consistently as observed in state-prediction-q12-h03.
- No evidence of additional swaps beyond moving the left R card to the front.
- Action cost is accounted for (1 press used).