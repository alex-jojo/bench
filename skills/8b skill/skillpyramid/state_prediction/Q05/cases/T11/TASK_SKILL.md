# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply K2's rearrangement rule based on BOTH_LEFT position case for red cards to predict the new queue state.

## Possible Strategies
1. Confirm K2's color (Red) and position case (BOTH_LEFT)
2. Identify source positions of both Red cards in the left half
3. Apply the fixed rearrangement rule for this key-color-case combination

## Retrieved Lessons
- For K2 with BOTH_LEFT case: Move the right Red card to position 4, shifting cards to the right as needed.

## Execution Checklist
- Confirm both Red cards (R98 and R89) are in positions 1-3
- Identify the right Red card (R89 at position 2)
- Move R89 to position 4
- Shift cards from position 3 (B55) to 2, position 4 (G41) to 3, and position 5 (B65) to 4
- Final queue: [R98, B55, G41, R89, B65, G27]

## Cautions
- Assumes fixed rearrangement rule for K2's BOTH_LEFT case
- Requires exact rule table for deterministic outcome
- Actions cost one press regardless of queue change

Current observations and environment feedback always override this skill.