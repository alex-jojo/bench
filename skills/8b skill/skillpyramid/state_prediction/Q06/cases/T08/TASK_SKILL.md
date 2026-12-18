# Predict K1 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when the color case is SPLIT, using predefined transformation patterns for green (G) cards.

## Possible Strategies
1. Identify positions of both G cards in the current queue.
2. Confirm the SPLIT case (one card in each half).
3. Apply K1's SPLIT case rearrangement rule to generate next_state.

## Retrieved Lessons
- **K1 SPLIT Rule**: Swap the left G card (position 3) with the first position of the right half (position 4), and the right G card (position 4) with the last position of the left half (position 3). This swaps positions 3 and 4.

## Execution Checklist
- **Identify G Positions**: Current queue has G34 (position 3) and G52 (position 4).
- **Confirm SPLIT**: One G in left half (position 3), one in right half (position 4).
- **Apply Swap**: Swap positions 3 and 4.
- **Resulting Queue**: [B37, B17, G52, G34, R92, R41]

## Cautions
- Assumes the rule for K1 SPLIT is to swap positions 3 and 4 based on the observed pattern. Other rules may apply in different contexts.
Current observations and environment feedback always override this skill.