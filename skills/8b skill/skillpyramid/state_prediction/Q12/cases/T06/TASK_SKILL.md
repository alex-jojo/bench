# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 with a SPLIT color case for Green cards.

## Possible Strategies
1. Confirm Green cards are in SPLIT positions (one in first half, one in second half)
2. Apply K2's SPLIT rearrangement rule: move the right Green card to position 3
3. Compute next_state by reordering source positions according to the rule

## Retrieved Lessons
- K2 (Green) SPLIT case: Move the right Green card to position 3. Example: G at positions 2 and 5 → move right G (position 5) to position 3.

## Execution Checklist
- Verify Green cards are in SPLIT positions (positions 2 and 5 in current queue)
- Move right Green card (position 5) to position 3
- Shift card originally at position 3 (B58) to position 5
- Maintain other cards in positions 1, 2, 4, 6

## Cautions
- Ensure correct identification of "right" Green card (higher numerical position)
- Verify position numbering follows 1 (front) to 6 (back) order
- Actions that leave the queue unchanged still cost one action

Current observations and environment feedback always override this skill.