# Queue State Prediction for Q07 (K3 Press)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (G) when both green cards are in positions 4-6 (BOTH_RIGHT) for instance Q07.

## Possible Strategies
1. Identify the two green cards (G4 and G24) in positions 5 and 6
2. Apply the K3-specific rule for BOTH_RIGHT configuration: shift both green cards left by one position and move the card originally in position 4 to the end
3. Verify the transformation matches observed behavior in trajectory H03

## Retrieved Lessons
- From *state-prediction-q07-h03*: When K3 (G) is pressed and green cards are in BOTH_RIGHT configuration, shift both green cards left by one position and move the card originally in position 4 to the end
- From *color-positional-rearrangement*: Confirm the spatial distribution is BOTH_RIGHT (positions 4-6) before applying the transformation

## Execution Checklist
1. Verify the current queue has green cards in positions 4-6 (BOTH_RIGHT)
   - Current queue: [B94, B63, R23, R5, G4, G24]
   - Green cards at positions 5 and 6 (BOTH_RIGHT confirmed)
2. Apply the K3-specific transformation:
   - Shift G4 from position 5 → position 4
   - Shift G24 from position 6 → position 5
   - Move R5 from original position 4 → position 6
3. Resulting queue: [B94, B63, R23, G4, G24, R5]

## Cautions
- This rule applies only to K3 (G) in BOTH_RIGHT configuration
- Does not handle edge cases with missing cards or unexpected configurations
- Position numbering is 1-indexed (positions 1-6 from front to back)

Current observations and environment feedback always override this skill.