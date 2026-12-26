# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) with the BOTH_LEFT case, ensuring the B cards are in positions 1–3 and the queue reflects the correct rearrangement.

## Possible Strategies
1. **Identify B Cards**: Locate both B cards in the current queue.
2. **Check Positions**: Confirm they are in the first half (positions 1–3) for BOTH_LEFT.
3. **Apply Rearrangement**: Swap B cards with first and third positions as per the BOTH_LEFT rule.
4. **Generate Prediction**: Output the resulting queue after the press.

## Retrieved Lessons
- **Key-Color Rearrangement**: For BOTH_LEFT, swap B cards with first and third positions (state-prediction-q04-h02).
- **Split Case Behavior**: While split cases involve moving right B to after left B, BOTH_LEFT swaps positions directly (key-color-queue-rearrangement).

## Execution Checklist
- **Locate B Cards**: Current queue is [R29, B20, B89, R31, G37, G35]. B cards are at positions 2 and 3 (BOTH_LEFT).
- **Apply BOTH_LEFT Rule**: Swap B cards with first and third positions. 
  - B20 (position 2) → position 1.
  - B89 (position 3) → position 3.
- **Resulting Queue**: [B20, R29, B89, R31, G37, G35]. No change, but action costs a turn.

## Cautions
- **No-Change Actions**: Pressing K3 when B cards are already in the first half may leave the queue unchanged.
- **Consistent Rules**: Ensure the same key and case always use the same rearrangement rule (BOTH_LEFT → swap first/third positions).
- **Budget Cost**: A press that leaves the queue unchanged still costs one action.

Current observations and environment feedback always override this skill.