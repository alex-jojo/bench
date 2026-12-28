# Color-Based Key Rearrangement Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with case BOTH_LEFT, applying the rearrangement rule for blue cards in the left half.

## Possible Strategies
1. Map K2 to blue (B) based on inspection_colors.
2. Locate both B cards in the current queue: B91 (pos 2) and B4 (pos 3).
3. Confirm case is BOTH_LEFT (both in positions 1–3).
4. Apply the rule for K2 (B) in BOTH_LEFT: move both B cards to first and last positions.
5. Generate next_state by rearranging the queue accordingly.

## Retrieved Lessons
- **K2 (B) in BOTH_LEFT**: Move both B cards to first and last positions (state-prediction-q09-h15).
- **Queue preservation**: Maintain six distinct cards while rearranging (color-based-key-rearrangement-framework).
- **Case consistency**: Same key/case always uses same rule (color-based-key-rearrangement-framework).

## Execution Checklist
- **Current queue**: [G12, B91, B4, G36, R10, R21]
- **Key pressed**: K2 (B)
- **Case**: BOTH_LEFT
- **Action**: Move B91 to position 1, B4 to position 6
- **Next state**: [B91, G12, G36, R10, R21, B4]

## Cautions
- Verify card positions before rearrangement.
- Action costs budget even if queue unchanged.
- Terminal reward depends on reaching the target state.