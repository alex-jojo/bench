# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) with a BOTH_RIGHT position case.

## Possible Strategies
1. Confirm B cards are in BOTH_RIGHT positions (4-6)
2. Execute K3's rearrangement rule for BOTH_RIGHT case
3. Generate predicted queue state

## Retrieved Lessons
- **detect-position-case-and-move**: Used to verify position cases and movement logic
- **state-prediction-q08-h17**: Specifies K3/B BOTH_RIGHT movement rules
- **state-prediction-q08-h18**: Confirms B card movement to left half for BOTH_RIGHT case

## Execution Checklist
1. **Verify Position Case**: Confirm B cards (B13, B50) are in positions 5 and 6 (BOTH_RIGHT)
2. **Apply Movement Rule**: 
   - Move leftmost B card (B13) to front of queue
   - Keep rightmost B card (B50) in position 6
3. **Generate Output**: 
   - New queue: [B13, R74, G22, G99, R55, B50]

## Cautions
- Movement rules are task-specific and depend on exact implementation
- Verify position case detection before applying movement
- Current observations always override this skill's predictions