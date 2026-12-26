# Color-Specific Key-Driven Card Rearrangement Based on Positional Cases

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with a SPLIT case, rearranging green cards to opposite halves.

## Possible Strategies
1. Identify K2's target color (green)
2. Locate both green cards in the queue
3. Determine positional case (SPLIT)
4. Apply rearrangement rule: move left green to end, right green to front

## Retrieved Lessons
- For SPLIT case: swap green cards to opposite halves (left to right, right to left)
- K2 (green) in SPLIT moves left green to end, right green to front
- Queue must maintain six distinct cards with two of each color

## Execution Checklist
- Identify green cards in current queue: G49 (position 2), G97 (position 5)
- Confirm positional case: SPLIT (one in left half, one in right half)
- Apply rearrangement rule: move G49 (left) to end, G97 (right) to front
- Modify queue: [G97, B48, B58, R10, R30, G49]

## Cautions
- Assumes consistent color distribution and positional case identification
- Valid only for K2 (green) in SPLIT case
- Current observations and environment feedback always override this skill