# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with color G in BOTH_RIGHT position case.

## Possible Strategies
1. Confirm G cards are in BOTH_RIGHT position (positions 4-6)
2. Apply K3's rearrangement rule for color G
3. Predict new queue state after movement

## Retrieved Lessons
- **card-position-state-and-movement**: K3 (G) in BOTH_RIGHT moves left card to left half.
- **state-prediction-q09-h09**: K3 (G) in BOTH_RIGHT triggers movement of left card to left half.
- **state-prediction-q09-h15**: Delegates movement logic to atomic skill for consistent behavior.

## Execution Checklist
1. **Verify Position State**: Confirm G cards (G81, G70) are in positions 5 and 6 (BOTH_RIGHT).
2. **Apply K3 Rule**: Move left card (G81 in position 5) to left half (positions 1-3).
3. **Update Queue**: 
   - Move G81 from position 5 to position 3.
   - Shift B33 (original position 3) to position 4.
   - Maintain G70 in position 6.
4. **Final Queue**: [R15, R56, G81, B33, B96, G70]

## Cautions
- Assumes consistent rearrangement rules for K3 and G.
- Requires valid action budget (1 press).
- No effect if cards are already in target positions.