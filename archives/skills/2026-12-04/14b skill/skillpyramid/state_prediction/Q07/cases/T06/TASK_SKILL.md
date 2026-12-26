# Queue Rearrangement Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (inspect color R) when the red cards are in the BOTH_LEFT position case.

## Possible Strategies
1. Identify both red cards in the queue
2. Confirm they are in positions 1-3 (BOTH_LEFT case)
3. Apply the K2-specific transformation for BOTH_LEFT case
4. Calculate the new queue configuration

## Retrieved Lessons
- From state-prediction-q07-h03: When K2 is pressed and red cards are in BOTH_LEFT configuration, position 1 and 5 are swapped
- From color-positional-rearrangement: The case classification must be accurate before applying transformations

## Execution Checklist
1. Verify the current queue state: [R43, R85, B70, G69, B10, G31]
2. Confirm inspection color for K2 is R (red)
3. Locate both red cards at positions 1 (R43) and 2 (R85)
4. Determine position case: BOTH_LEFT (both in positions 1-3)
5. Apply K2 transformation for BOTH_LEFT case: Swap position 1 with position 5
6. Calculate new queue: [B10, R85, B70, G69, R43, G31]

## Cautions
- Only applies to K2 presses with red cards in BOTH_LEFT configuration
- Transformation rules may vary for different keys and position cases
- Always verify the position case before applying transformations

Current observations and environment feedback always override this skill.