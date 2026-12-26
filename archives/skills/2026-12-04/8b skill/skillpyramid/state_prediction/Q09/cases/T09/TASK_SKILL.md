# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (G) when both G cards are in the left half (BOTH_LEFT).

## Possible Strategies
1. Confirm the position case (BOTH_LEFT) for color G.
2. Apply K3's rearrangement rule for BOTH_LEFT configuration.
3. Calculate the new queue state after card movement.

## Retrieved Lessons
- **card-position-state-and-movement**: K3 (G) in BOTH_LEFT moves both cards to the right half (positions 4-6).
- **state-prediction-q09-h09**: K3 (G) in BOTH_LEFT requires moving both cards to the right half.
- **state-prediction-q09-h08**: K3 (G) in BOTH_LEFT triggers movement to the right half.

## Execution Checklist
1. **Confirm Position Case**: Verify both G cards (G25, G11) are in positions 1-3 (BOTH_LEFT).
2. **Apply Movement Rule**: Move both G cards to the right half (positions 4-6).
3. **Calculate New Queue**:
   - Original queue: [G25, G11, R75, B98, B85, R38]
   - After moving G25 and G11 to positions 4 and 5: [R75, B98, B85, G25, G11, R38]

## Cautions
- Assumes consistent rules for K3/G in BOTH_LEFT.
- Requires accurate position case identification.
- No effect if cards are already in target positions.