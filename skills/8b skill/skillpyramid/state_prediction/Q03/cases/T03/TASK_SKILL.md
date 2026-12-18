# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when the color case is SPLIT and the inspected color is R.

## Possible Strategies
1. Identify positions of both R cards in the current queue.
2. Apply the rearrangement rule for K2 in SPLIT case.
3. Generate the next_state by applying the determined movement.

## Retrieved Lessons
- **K2 SPLIT Rule**: Move the left R card to the next position in the left half (incrementally). This is derived from observed patterns in state-prediction-q03-h16 where pressing K2 in SPLIT cases shifts the left R card rightward within the left half.
- **Position Classification**: Confirm the SPLIT case by verifying one R card in the left half (positions 1-3) and one in the right half (positions 4-6).

## Execution Checklist
1. **Identify R Card Positions**: 
   - Current queue: [G37, R60, B28, G89, B21, R89]
   - R cards are at positions 2 (R60) and 6 (R89) → SPLIT case.
2. **Apply K2 SPLIT Rule**: 
   - Move the left R card (position 2) to the next position in the left half (position 3).
3. **Generate next_state**: 
   - Swap R60 from position 2 to position 3.
   - Resulting queue: [G37, B28, R60, G89, B21, R89].

## Cautions
- Assumes consistent incremental movement of the left R card in SPLIT cases.
- Verify position classification before applying rules.
- No fallback for unobserved cases (e.g., K2 BOTH_LEFT).