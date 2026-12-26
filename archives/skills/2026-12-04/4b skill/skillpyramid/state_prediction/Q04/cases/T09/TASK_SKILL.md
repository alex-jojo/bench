# Key-Color Queue Rearrangement Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with color B and case BOTH_RIGHT, based on color positioning and rearrangement rules.

## Possible Strategies
1. Identify the target color (B for K3) and case (BOTH_RIGHT).
2. Locate the two B cards in the current queue.
3. Apply the BOTH_RIGHT rule: swap the two B cards with the first and last positions of the queue.

## Retrieved Lessons
- **BOTH_RIGHT Rule**: When both cards of the inspected color are in positions 4–6, pressing the key swaps them with the first and last positions of the queue (state-prediction-q04-h07).
- **Consistent Case Application**: The same key and case always use the same rearrangement rule (key-color-queue-rearrangement).
- **Unchanged Queues Cost Actions**: Even if the queue remains unchanged, the action still consumes a budget point (key-color-queue-rearrangement).

## Execution Checklist
1. **Identify Target Color**: Confirm the key color is B (K3).
2. **Locate B Cards**: In the current queue [R17, G84, G21, B80, B31, R93], B cards are at positions 4 and 5 (BOTH_RIGHT case).
3. **Apply BOTH_RIGHT Rule**: Swap the two B cards with the first and last positions:
   - B80 (position 4) → position 1
   - B31 (position 5) → position 6
   - Shift other cards to fill gaps:
     - R17 (position 1) → position 4
     - R93 (position 6) → position 5
4. **Verify Result**: The new queue becomes [B80, G84, G21, R17, R93, B31].

## Cautions
- **Case Consistency**: Ensure the case (BOTH_RIGHT) matches the current card positions.
- **Unchanged Queues**: If the queue remains unchanged after a press, the action still costs a budget point.
- **Ambiguity in Rules**: The exact mechanics for BOTH_LEFT and BOTH_RIGHT are not fully determined, but the BOTH_RIGHT rule applies here based on the provided evidence.

Current observations and environment feedback always override this skill.