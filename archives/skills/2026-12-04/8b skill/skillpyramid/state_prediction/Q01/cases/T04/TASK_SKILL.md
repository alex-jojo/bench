# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color B) when the cards are in a split positional case.

## Possible Strategies
1. Identify both B cards in the queue.
2. Confirm the split case (one in left half, one in right half).
3. Apply the color-specific rearrangement rule for K2 in split cases.

## Retrieved Lessons
- **state-prediction-q01-h17**: For K2 (Blue) in split cases, pressing the key swaps the two B cards.
- **state-prediction-q01-h06**: Pressing a key swaps the two cards of its color, regardless of positional context.
- **color-positioned-card-rearrangement**: The rearrangement depends on the key and positional case.

## Execution Checklist
1. **Identify B cards**: Current queue has B83 (position 2) and B5 (position 5).
2. **Confirm split case**: One B card in left half (positions 1–3), one in right half (positions 4–6).
3. **Apply swap rule**: Pressing K2 swaps the two B cards, resulting in B5 (position 5) and B83 (position 2) exchanging places.

## Cautions
- Assumes the split case detection is accurate.
- Requires verified color card positions to avoid incorrect swaps.
- If the split case rule differs, the outcome may vary.

Current observations and environment feedback always override this skill.