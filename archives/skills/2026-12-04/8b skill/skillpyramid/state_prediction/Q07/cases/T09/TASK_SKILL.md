# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color G) with a BOTH_LEFT position case.

## Possible Strategies
1. Classify the position case for color G using the shared `color-position-case-handling` skill.
2. Apply G-specific rearrangement rules for the BOTH_LEFT case.
3. Generate the predicted queue state based on the transformation rules.

## Retrieved Lessons
- **color-position-case-handling**: Confirms G cards are in positions 1 and 3 (BOTH_LEFT).
- **state-prediction-q07-h10**: For K3 (G) in BOTH_LEFT, move both cards to the right half (positions 4–6).
- **state-prediction-q07-h03**: For K3 (G) in BOTH_LEFT, reposition both cards to the right half.

## Execution Checklist
1. **Verify Position Case**:
   - Confirm G cards are at positions 1 (G30) and 3 (G5) → BOTH_LEFT.
2. **Apply Transformation**:
   - Move G30 (position 1) to position 4.
   - Move G5 (position 3) to position 6.
   - Shift cards in positions 4 and 6 left to make space.
3. **Generate Output**:
   - New queue: [R31, B44, B64, G30, R59, G5].

## Cautions
- Assumes consistent rearrangement rules for K3 (G) in BOTH_LEFT.
- Requires accurate initial position case detection.
- No explicit rules for G in BOTH_LEFT beyond moving to the right half.