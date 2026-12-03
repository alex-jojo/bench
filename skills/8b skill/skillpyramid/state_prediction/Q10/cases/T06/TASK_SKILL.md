# Predict K3 Rearrangement with BOTH_RIGHT R Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Red) when both R cards are in the RIGHT half (positions 4–6), applying position-based rearrangement rules.

## Possible Strategies
1. Confirm R cards are in BOTH_RIGHT positions (4–6)
2. Apply K3 press rule: Move both R cards to the LEFT half (positions 1–3)
3. Predict new queue state after rearrangement

## Retrieved Lessons
- **position-based-card-rearrangement**: BOTH_RIGHT → move cards to LEFT half
- **state-prediction-q10-h08**: K3 (R) in BOTH_RIGHT moves cards to LEFT half
- **state-prediction-q10-h11**: K3 (R) in BOTH_RIGHT triggers position-based rearrangement

## Execution Checklist
1. **Verify R card positions**: Confirm R63 (position 4) and R84 (position 5) are in RIGHT half
2. **Apply K3 press rule**: Move both R cards to LEFT half (positions 1–3)
3. **Predict new queue**:
   - Original LEFT half: [G78, B60, B27]
   - Move R63 to position 1, R84 to position 2
   - Shift original LEFT cards to RIGHT: [G78, B60] move to positions 4 and 5
   - Final queue: [R63, R84, B27, G78, B60, G1]

## Cautions
- Assumes consistent rearrangement rules for same key/case pairs
- Requires valid position case verification
- No direct swaps; relies on position-based movement logic