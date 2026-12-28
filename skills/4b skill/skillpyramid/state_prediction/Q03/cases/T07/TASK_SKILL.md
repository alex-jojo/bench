# Color-Based Queue Rearrangement for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Define a unified framework for predicting queue states after K1 (Green) key presses with BOTH_RIGHT case, ensuring alignment with observed patterns and rules.

## Possible Strategies
1. Identify the two Green cards in the current queue.
2. Verify their positions (BOTH_RIGHT: both in positions 4–6).
3. Apply the rearrangement rule for K1-G in BOTH_RIGHT: swap the two Green cards.

## Retrieved Lessons
- **key-press-rearrangement-color-queue-pattern**: Applies swap rules for BOTH_LEFT/BOTH_RIGHT cases.
- **state-prediction-q03-h11**: Confirms K1-G in BOTH_LEFT/BOTH_RIGHT swaps Green cards.
- **state-prediction-q03-h09**: Defines specific rules for K1-G in BOTH_LEFT (swap first with fifth), but this case is BOTH_RIGHT.

## Execution Checklist
1. **Inspect Color**: Confirm the inspected color is Green (K1).
2. **Locate Green Cards**: Identify positions of Green cards in the current queue.
3. **Verify Case**: Ensure both Green cards are in positions 4–6 (BOTH_RIGHT).
4. **Apply Rule**: Swap the two Green cards (positions 4 and 5).
5. **Update Queue**: Rearrange the queue according to the swap, preserving the six distinct card IDs.

## Cautions
- Same key/case combination always uses identical rearrangement rule.
- Position checks must be done before each press.
- Unresolved cases (e.g., K3-B in BOTH_LEFT) are not explicitly defined in this abstract skill.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.