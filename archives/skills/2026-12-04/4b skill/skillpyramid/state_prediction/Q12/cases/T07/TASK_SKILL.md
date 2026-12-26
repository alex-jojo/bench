# Predict Queue After K3 Press with R Color and Right Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color R) with the positional case BOTH_RIGHT, applying color-specific rearrangement rules.

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Confirm they are in positions 4–6 (BOTH_RIGHT case).
3. Apply the rearrangement rule for BOTH_RIGHT: swap the two R cards within the right half.
4. Output the modified queue.

## Retrieved Lessons
- **color-specific-key-driven-card-rearrangement-based-on-positional-cases**: Rearrangement depends on positional case (BOTH_LEFT, BOTH_RIGHT, SPLIT). For BOTH_RIGHT, swap cards within the same half.
- **state-prediction-q12-h09**: When both cards are in the right half, they are swapped and moved to the left half. However, this may vary based on key color and context.

## Execution Checklist
1. **Identify R Cards**: Locate the two R cards in the queue. Current queue: R12 (pos 4), R95 (pos 6).
2. **Confirm Positional Case**: Both R cards are in positions 4–6 → BOTH_RIGHT.
3. **Apply Rearrangement Rule**: Swap the two R cards within the right half. New positions: R95 (pos 4), R12 (pos 6).
4. **Modify Queue**: Adjust the queue to reflect the swap. Resulting queue: G76 B60 B41 R95 G21 R12.

## Cautions
- Positional case rules may vary based on key color and context. Verify queue state after execution.
- Ambiguities in rules (e.g., "move to left half") may require further clarification.
- Pressing a key that leaves the queue unchanged still costs an action.

Current observations and environment feedback always override this skill.