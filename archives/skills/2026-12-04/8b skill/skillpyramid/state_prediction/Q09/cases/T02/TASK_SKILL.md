# Color-Position Rearrangement for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when blue cards (B) are in BOTH_RIGHT positions.

## Possible Strategies
1. Confirm B cards are in positions 4-6 (BOTH_RIGHT)
2. Apply K2's color-specific movement pattern (no change for BOTH_RIGHT)
3. Predict queue state after press

## Retrieved Lessons
- **card-position-state-and-movement**: K2 (Blue) has no movement effect when both cards are in BOTH_RIGHT positions.
- **state-prediction-q09-h09**: K2 (Blue) moves both cards to the right half when in BOTH_LEFT, but no change when already in BOTH_RIGHT.
- **state-prediction-q09-h17**: Delegates to shared skill for consistent key-color rearrangement logic.

## Execution Checklist
- **Verify Position State**: Confirm B cards are in positions 4-6 (BOTH_RIGHT)
- **Apply Movement Rule**: No change required for K2 with BOTH_RIGHT B cards
- **Predict Queue**: Maintain current order as no rearrangement occurs

## Cautions
- Ensure position state verification before applying movement rules
- No effect if cards are already in target positions (BOTH_RIGHT for K2)
- Consistent application of key-color case rules is critical

Current observations and environment feedback always override this skill.