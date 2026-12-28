# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (Blue) with the BOTH_LEFT case, applying color-based rearrangement rules.

## Possible Strategies
1. Identify K1's target color (Blue) and case (BOTH_LEFT).
2. Locate both Blue cards in the current queue.
3. Validate their positions (both in 1-3).
4. Apply the BOTH_LEFT rearrangement rule for K1.
5. Generate the resulting queue state.

## Retrieved Lessons
- **color-based-key-driven-card-rearrangement-merged**: Maps keys to colors and defines case-based rules.
- **state-prediction-q12-h17**: Specifies K1 (B) with SPLIT swaps the left B to position 2.
- **state-prediction-q12-h07**: States that for K1 (B) in BOTH_LEFT, the second B card is moved to the second half.

## Execution Checklist
1. Confirm K1's color (B) and case (BOTH_LEFT).
2. Locate both B cards in the current queue: positions 2 (B35) and 3 (B36).
3. Validate positions: both in 1-3 (BOTH_LEFT).
4. Apply rule: Move the second B card (position 3) to the second half (position 4).
5. Rearrange the queue: G23, B35, R21, B36, R80, G98.

## Cautions
- The same key-case pair uses consistent rules across states.
- Pressing may leave the queue unchanged but still consumes an action.
- Position checks must match the current queue's state.

Current observations and environment feedback always override this skill.