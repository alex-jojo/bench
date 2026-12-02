# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when the color R has a split position case (one card in left half, one in right half).

## Possible Strategies
1. Confirm the split case for color R using `color-position-case-handling`.
2. Apply the split-case rearrangement rule for K2 (R) as defined in `state-prediction-q07-h07`.
3. Predict the resulting queue configuration after the transformation.

## Retrieved Lessons
- **color-position-case-handling**: Classifies R cards as SPLIT (positions 1 and 5).
- **state-prediction-q07-h07**: For K2 split, move the left R card to the right half.
- **state-prediction-q07-h10**: Confirms movement logic for K2 split cases.

## Execution Checklist
1. **Verify Split Case**: Confirm R cards are in positions 1 (left) and 5 (right).
2. **Apply K2 Rule**: Move the left R card (position 1) to the right half (positions 4–6).
3. **Predict Result**: The new queue will have R cards at positions 4 and 5, with the left R card (R88) moved to position 4.

## Cautions
- Assumes consistent rearrangement rules for K2 split cases.
- Requires valid split case confirmation before applying transformations.
- No evidence for untested cases (e.g., K2 in BOTH_LEFT/BOTH_RIGHT).

Current observations and environment feedback always override this skill.