# Key Press Rearrangement Rules Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color B in a SPLIT case.

## Possible Strategies
1. Identify the two B cards in the current queue
2. Determine their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT)
3. Apply the rearrangement rule for the case (SPLIT)
4. Generate the new queue state by swapping the two B cards

## Retrieved Lessons
- Key press action for K1 reverses the order of the two B cards regardless of their initial positions (state-prediction-q05-h14)
- SPLIT case requires swapping the two cards (key-press-rearrangement-color-position)
- The rule (BOTH_LEFT, BOTH_RIGHT, or SPLIT) determines the positions before the press but does not affect the action's effect (key-press-rearrangement-color-position)

## Execution Checklist
1. Identify the two B cards in the current queue:
   - Positions 3: B64, 4: B87

2. Determine the case:
   - One card in left half (position 3), one in right half (position 4) → SPLIT

3. Apply the SPLIT rule:
   - Swap the two B cards (positions 3 and 4)

4. Generate new queue:
   - R70, G82, B87, B64, G76, R31

## Cautions
- The action always swaps the two cards of the inspected color regardless of position
- The rule (BOTH_LEFT, BOTH_RIGHT, or SPLIT) determines the positions before the press but does not alter the action's effect
- Current observations and environment feedback always override this skill