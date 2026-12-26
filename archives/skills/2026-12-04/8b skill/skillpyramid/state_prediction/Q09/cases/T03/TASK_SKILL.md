# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 when the color G cards are in a split position state (one in left half, one in right half).

## Possible Strategies
1. Confirm the current position state of G cards (SPLIT).
2. Apply K3-specific movement rules for split positions.
3. Predict the resulting queue configuration after the movement.

## Retrieved Lessons
- **card-position-state-and-movement**: K3 (G) in SPLIT state moves the left card to the left half.
- **state-prediction-q09-h09**: Pressing K3 when G cards are split moves them to the left half (BOTH_LEFT).
- **state-prediction-q09-h15**: Delegates position-state detection and movement logic to the shared atomic skill.

## Execution Checklist
1. **Confirm Position State**: Verify G cards are in split positions (G91 at position 3, G95 at position 4).
2. **Apply K3 Rule**: Execute K3 press, moving the left card (G91) to the left half.
3. **Predict Result**: Both G cards will be in the left half (positions 1–3). The exact positions depend on movement logic, but the key outcome is both cards in the left half.

## Cautions
- Assumes consistent rearrangement rules for K3/G split case.
- Requires valid position-state detection.
- No effect if cards are already in target positions.