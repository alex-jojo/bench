# Predict K1 Split R Queue State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 (Red) when the color positions are in a SPLIT state, using color-position swap rules.

## Possible Strategies
1. Identify the positions of both Red cards in the current queue.
2. Apply the SPLIT case rule for K1/R, which involves moving the left card to the front while keeping the right card in place.
3. Validate the resulting queue configuration against observed patterns from similar cases.

## Retrieved Lessons
- **color-position-swap**: Defines movement rules for cards based on color and position state (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q11-h03**: Indicates that for K1/R SPLIT cases, the left card moves to the front, while the right card remains in its position.
- **state-prediction-q11-h07**: Confirms that color-specific rearrangement rules apply consistently for K1/R.

## Execution Checklist
1. **Identify R Card Positions**: Confirm Red cards are at positions 3 (R15) and 6 (R29) in the current queue.
2. **Apply SPLIT Rule for K1/R**: 
   - Move the left card (R15 at position 3) to the front (position 1).
   - Leave the right card (R29 at position 6) unchanged.
3. **Predict Resulting Queue**: 
   - The new queue will be [R15, G25, G47, B46, B5, R29].

## Cautions
- Ensure no unintended displacement of non-Red cards.
- Verify that the SPLIT case criteria are met before applying the rearrangement.
- Account for potential position state dependencies in subsequent steps.

Current observations and environment feedback always override this skill.