# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color R) with a BOTH_RIGHT position case.

## Possible Strategies
1. Identify the positions of both R cards in the current queue.
2. Verify the position case (BOTH_RIGHT) for color R.
3. Apply the color-specific rearrangement rule for BOTH_RIGHT (move both R cards to the left half).

## Retrieved Lessons
- **color-position-rearrangement-schema**: BOTH_RIGHT case requires moving both cards to the left half (positions 1–3).
- **state-prediction-q12-h13**: When both R cards are in the right half, pressing K3 swaps the rightmost R card with the first card in the queue. The left R card may be moved to the second position in the left half.

## Execution Checklist
1. **Identify R card positions**: Current queue has R12 (position 4) and R95 (position 6).
2. **Verify position case**: Both R cards are in positions 4–6 (BOTH_RIGHT).
3. **Apply rule**: 
   - Swap R95 (position 6) with G76 (position 1).
   - Swap R12 (position 4) with B60 (position 2).
4. **Resulting queue**: [R95, R12, B41, G76, B60, G21]

## Cautions
- Assumes the rule for BOTH_RIGHT applies directly. Unobserved cases (e.g., K3 with BOTH_LEFT) may require additional data.
- Action cost is incurred regardless of queue change.
Current observations and environment feedback always override this skill.