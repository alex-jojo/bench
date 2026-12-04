# Queue State Prediction for K2 (Split Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 when the inspected red cards are in a SPLIT configuration (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the two red cards in the current queue
2. Confirm they are in a SPLIT configuration (one in left half, one in right half)
3. Apply the K2-specific SPLIT rearrangement rule: swap positions 1 and 5
4. Validate the resulting queue configuration

## Retrieved Lessons
- From "color-positional-rearrangement": The SPLIT case requires identifying cards in opposite halves of the queue
- From "state-prediction-q07-h02": K2's SPLIT case specifically swaps positions 1 and 5

## Execution Checklist
1. Confirm K2 inspects red color (R)
2. Locate both red cards in current queue:
   - Current queue: [B90, B77, R83, G36, R15, G38]
   - Red cards: R83 (position 3), R15 (position 5)
3. Validate SPLIT configuration:
   - R83 in left half (positions 1-3)
   - R15 in right half (positions 4-6)
4. Apply K2's SPLIT rule: swap positions 1 and 5
   - Before: [B90, B77, R83, G36, R15, G38]
   - After: [R15, B77, R83, G36, B90, G38]

## Cautions
- Only applicable when exactly two red cards exist in the queue
- Does not handle edge cases where red cards are not in valid SPLIT configuration
- Ensure queue IDs remain unchanged if no actual swap occurs (though this case requires a swap)

Current observations and environment feedback always override this skill.