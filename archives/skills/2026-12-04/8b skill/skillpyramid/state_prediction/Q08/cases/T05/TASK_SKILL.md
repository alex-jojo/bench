# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (color R) with a BOTH_RIGHT position case using predefined rearrangement rules.

## Possible Strategies
1. Confirm the position case (BOTH_RIGHT) for color R.
2. Apply K2-specific movement rule for BOTH_RIGHT case: swap the two R cards.
3. Compute the resulting queue state.

## Retrieved Lessons
- **detect-position-case-and-move**: Use position-case detection to classify card positions.
- **state-prediction-q08-h17**: Apply K2/R-specific movement rules for BOTH_RIGHT case (swap positions).
- **state-prediction-q08-h04**: Observed movement for K2/R in BOTH_RIGHT involves swapping R cards in the right half.

## Execution Checklist
- **Confirm Position Case**: Verify both R cards (R38 at position 4, R83 at position 6) are in positions 4–6.
- **Apply Movement Rule**: Swap R38 (position 4) and R83 (position 6).
- **Compute New Queue**: Resulting queue is [G57, G44, B32, R83, B44, R38].

## Cautions
- Assumes movement rules are consistent across instances.
- Requires exact position case matching (BOTH_RIGHT).
- No action is executed; this is a prediction skill.