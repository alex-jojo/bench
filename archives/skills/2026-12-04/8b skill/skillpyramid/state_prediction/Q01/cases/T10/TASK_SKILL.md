# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when both B cards are in the right half (positions 4–6).

## Possible Strategies
1. Confirm K2 corresponds to color B using `inspection_colors`.
2. Verify the position case is BOTH_RIGHT for B cards.
3. Apply the color-specific rearrangement rule for BOTH_RIGHT (move left B card to front).

## Retrieved Lessons
- **state-prediction-q01-h17**: For BOTH_RIGHT, pressing K2 (B) moves the left B card to the front (position 1), leaving the right B card in place.
- **state-prediction-q01-h06**: Pressing a key swaps the two cards of its color, but this is overridden by position-specific rules in `state-prediction-q01-h17`.
- **color-positioned-card-rearrangement**: Positional context (BOTH_RIGHT) dictates the rearrangement rule.

## Execution Checklist
1. **Verify Color Mapping**: Confirm K2 → B via `inspection_colors`.
2. **Check Position Case**: Ensure both B cards are in positions 4–6 (current queue: B93 at 5, B91 at 6).
3. **Apply Rule**: Move the left B card (B93 at position 5) to the front (position 1), leaving B91 at position 6.
4. **Output Result**: New queue is `[B93, R67, G63, G90, R46, B91]`.

## Cautions
- Assumes the rule from `state-prediction-q01-h17` applies (left B card moves to front) and overrides general swap rules.
- Requires accurate verification of the position case before applying the rule.
Current observations and environment feedback always override this skill.