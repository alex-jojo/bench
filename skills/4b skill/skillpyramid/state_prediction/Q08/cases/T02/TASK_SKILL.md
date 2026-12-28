# Color-Position Queue Rearrangement through K1 (G) Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color G) with the BOTH_RIGHT positional case, applying color-position-based rearrangement rules.

## Possible Strategies
1. Identify G cards in the queue
2. Confirm they are in positions 4-6 (BOTH_RIGHT case)
3. Apply the rule that swaps G cards in the right half while preserving other cards
4. Generate the new queue state

## Retrieved Lessons
- K1 (G) in BOTH_RIGHT case: Queue remains unchanged (state-prediction-q08-h17)
- Color-position rules prioritize positional states over card identity (color-position-queue-rearrangement)
- Key presses cost actions even if queue remains unchanged (framework constraints)

## Execution Checklist
1. Confirm G cards are in positions 4-6:
   - Current queue: G87 (position 4), G32 (position 5) → BOTH_RIGHT case
2. Apply K1 press rule:
   - BOTH_RIGHT → no swaps, queue remains unchanged
3. Verify output matches initial queue:
   - [B87, B3, R21, G87, G32, R58]

## Cautions
- Rule application depends on key-color and case; unchanged queue still costs action
- Verify that the same key and branch use the same rearrangement rule each time
- If the queue changes, recheck positional states and rule applicability