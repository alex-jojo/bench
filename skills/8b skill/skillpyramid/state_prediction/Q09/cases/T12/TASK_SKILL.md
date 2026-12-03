# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with color B inspection and BOTH_LEFT position case.

## Possible Strategies
1. Confirm both B cards are in positions 1-3 (BOTH_LEFT)
2. Apply K2's color-specific movement rules for BOTH_LEFT case
3. Predict resulting queue configuration

## Retrieved Lessons
- **card-position-state-and-movement**: K2 (Blue) in BOTH_LEFT case moves right card to end of queue (position 6)
- **state-prediction-q09-h09**: K2 (Blue) in BOTH_LEFT case moves both cards to right half (BOTH_RIGHT)
- **state-prediction-q09-h08**: Key-color rearrangement rules delegate to shared atomic skill for consistent behavior

## Execution Checklist
- **Verify Position State**: Confirm B cards are in positions 1-3 (BOTH_LEFT)
- **Apply Movement Rule**: Move right B card (position 3) to end of queue (position 6)
- **Update Queue**: Reconstruct queue with B4 at position 6 and other cards shifted left

## Cautions
- Ensure consistent application of rules for same key-color pairs
- Verify position state before applying transformations
- No effect if cards are already in target positions

Current observations and environment feedback always override this skill.