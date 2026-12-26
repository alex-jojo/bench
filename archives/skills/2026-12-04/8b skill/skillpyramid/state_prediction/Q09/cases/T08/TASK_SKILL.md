# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when the G cards are in a split position (one in left half, one in right half).

## Possible Strategies
1. Confirm the current positions of G cards (positions 3 and 6) match the SPLIT case.
2. Apply the movement rule for K3 (G) in SPLIT case: move the right card (G84 at position 6) to the left half (positions 1-3).
3. Predict the new queue state after rearrangement.

## Retrieved Lessons
- **card-position-state-and-movement**: K3 in SPLIT case moves the right card to the left half.
- **state-prediction-q09-h09**: Pressing K3 when split moves G cards to the left half (BOTH_LEFT).
- **state-prediction-q09-h15**: Delegates position-state detection and movement logic to the shared skill.

## Execution Checklist
1. **Confirm Position State**: Verify G cards are at positions 3 (left) and 6 (right) → SPLIT.
2. **Apply Movement Rule**: Move G84 (right card) from position 6 to left half (positions 1-3). Since position 3 is already occupied by G13, move G84 to position 4 (right half) → this contradicts the expected outcome. 
3. **Predict New Queue**: If movement is not possible, queue remains unchanged. However, based on retrieved skills, G cards are moved to the left half, resulting in positions 3 and 4 (but 4 is right half). This suggests an error in movement rules.

## Cautions
- Assumes consistent rearrangement rules for K3/G split case.
- May fail if position-state detection errors occur.
- Movement rules for K3 in SPLIT case may have ambiguities in the shared skill.