# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 when both B cards are in the left half (BOTH_LEFT) using color-specific movement rules.

## Possible Strategies
1. Confirm both B cards are in positions 1-3 (BOTH_LEFT)
2. Apply K2's rule for BOTH_LEFT: move the right B card to the end of the queue (position 6)
3. Calculate the new queue state after rearrangement

## Retrieved Lessons
- **card-position-state-and-movement**: K2's BOTH_LEFT rule moves the right card to position 6
- **state-prediction-q09-h09**: K2 press on BOTH_LEFT positions transfers both B cards to the right half
- **state-prediction-q09-h08**: Use position state detection to trigger movement logic

## Execution Checklist
1. **Verify Position State**: Confirm B cards are at positions 1 (B3) and 3 (B80) - BOTH_LEFT
2. **Apply K2 Rule**: 
   - Identify right card (B80 at position 3)
   - Move it to position 6
   - Shift cards 4-5 left to create space
3. **Resulting Queue**: [B3, G90, G96, R52, R90, B80]

## Cautions
- Ensure the same action doesn't leave the queue unchanged (still costs an action)
- Verify the position case changes from BOTH_LEFT to SPLIT after rearrangement
- Maintain fixed card IDs in the queue