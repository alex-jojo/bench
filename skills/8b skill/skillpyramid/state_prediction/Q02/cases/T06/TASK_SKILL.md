# Predict K2 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with a SPLIT color case by applying color-based positional rules for Green cards.

## Possible Strategies
1. Identify the positions of the two Green cards in the current queue.
2. Confirm the SPLIT case (one card in left half, one in right half).
3. Apply the predefined rule for K2 in SPLIT case: swap positions 3 and 6.

## Retrieved Lessons
- **state-prediction-q02-h08**: K2 (Green) in SPLIT case swaps positions 3 and 6.
- **state-prediction-q02-h16**: K2 (Green) in SPLIT case moves rightmost Green to end, but this conflicts with direct examples.

## Execution Checklist
- **Identify Green Cards**: Current queue has G54 (position 3) and G82 (position 6).
- **Confirm SPLIT Case**: Position 3 (left half) and position 6 (right half) → valid SPLIT.
- **Apply Rule**: Swap positions 3 and 6 → new queue: [R36, B29, G82, R24, B92, G54].

## Cautions
- Assumes direct swap rule for SPLIT cases; may conflict with other rules if applied to different scenarios.
- Action consumes budget even if queue appears unchanged.
Current observations and environment feedback always override this skill.