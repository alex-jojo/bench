# Predict K3 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color R) with a split position case (one card in each half) based on known rearrangement rules.

## Possible Strategies
1. Identify the positions of both R cards in the current queue.
2. Apply the K3 split rearrangement rule from retrieved skills.
3. Generate the next_state by swapping the R cards according to the rule.

## Retrieved Lessons
- **K3 Split Rule**: From state-prediction-q06-h06, pressing K3 with a split case moves the left R card to position 1 (no change) and the right R card to position 4. This swaps the right R card from position 6 to position 4, shifting the card originally at position 4 to position 6.

## Execution Checklist
- **Identify R Positions**: Current queue has R cards at positions 1 (R33) and 6 (R55).
- **Apply K3 Split Rule**: Move R55 (position 6) to position 4. The card at position 4 (G66) shifts to position 6.
- **Generate Next State**: The new queue becomes [R33, B13, B67, R55, G91, G66].

## Cautions
- Assumes the rule from state-prediction-q06-h06 applies directly. Other rules (e.g., state-prediction-q06-h15) may suggest different swaps, but this skill prioritizes the most explicitly stated rule for K3 split cases.
- No further validation is performed; the rule is applied as-is based on the provided context.