# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Green) with a BOTH_RIGHT position case, applying color-specific rearrangement rules.

## Possible Strategies
1. Verify the current positions of Green cards (G27 at 4, G99 at 6) confirm BOTH_RIGHT.
2. Apply the rule for K2 (Green) in BOTH_RIGHT: move the left Green card (position 4) to position 5.
3. Predict the resulting queue configuration.

## Retrieved Lessons
- **color-position-rearrangement-schema**: BOTH_RIGHT requires moving both cards to the left half, but specific rules for Green in BOTH_RIGHT involve moving the left card to position 5.
- **state-prediction-q12-h01**: K2 (Green) in BOTH_RIGHT moves the left Green card to position 5.
- **state-prediction-q12-h03**: K2 (Green) in BOTH_RIGHT involves moving the left card to position 5.

## Execution Checklist
1. **Verify Position Case**: Confirm G27 (position 4) and G99 (position 6) are in positions 4–6 (BOTH_RIGHT).
2. **Apply Rule**: Move G27 (left Green card) from position 4 to position 5.
3. **Predict Result**: The queue becomes [R43, B66, R13, B3, G27, G99].

## Cautions
- Ensure the rule applies only to observed cases (BOTH_RIGHT for Green).
- No action is taken for G99 (position 6) as it remains in the right half.
- The action consumes one budget unit regardless of queue change.

Current observations and environment feedback always override this skill.