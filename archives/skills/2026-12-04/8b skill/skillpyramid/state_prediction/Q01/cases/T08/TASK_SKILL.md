# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (color B) when both target cards are in the left half (positions 1–3).

## Possible Strategies
1. Identify the target color (B for K2) and verify the BOTH_LEFT positional case.
2. Apply the color-specific rearrangement rule for BOTH_LEFT: move the right card of the target color to the end of the queue.
3. Validate the result against observed patterns in retrieved skills.

## Retrieved Lessons
- **state-prediction-q01-h13**: For BOTH_LEFT cases, pressing K2 moves the right B card to position 6.
- **state-prediction-q01-h06**: Pressing a key swaps the two cards of its color, but this rule is overridden for BOTH_LEFT cases.
- **color-positioned-card-rearrangement**: Positional context (BOTH_LEFT) dictates specific rearrangement behavior.

## Execution Checklist
1. **Verify Positional Case**: Confirm both B cards are in positions 1–3 (current queue: B76 [pos 1], B63 [pos 2]).
2. **Apply Rule**: Move the right B card (B63) to position 6.
3. **Resulting Queue**: [B76, R16, R25, G36, G31, B63].

## Cautions
- Assumes consistent behavior for K2 in BOTH_LEFT cases as observed in retrieved skills.
- Overrides general swap rules (state-prediction-q01-h06) for positional-specific behavior.
Current observations and environment feedback always override this skill.