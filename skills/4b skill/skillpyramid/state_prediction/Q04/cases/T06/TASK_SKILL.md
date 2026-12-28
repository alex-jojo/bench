# Predict K2 (Green) with BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Green) with BOTH_RIGHT case, applying color-specific rearrangement rules based on card positions.

## Possible Strategies
1. Identify the color (Green) associated with K2.
2. Confirm both Green cards are in positions 4-6 (BOTH_RIGHT case).
3. Apply the rearrangement rule for K2 in BOTH_RIGHT: swap the left Green card to the left end and the right Green card to the right end.

## Retrieved Lessons
- **K2 (G) - BOTH_RIGHT**: Swap left Green card to left end, right Green card to right end (state-prediction-q04-h19).
- **Color-specific case rules**: Use branch (BOTH_LEFT/BOTH_RIGHT/SPLIT) to determine rearrangement (color-driven-card-rearrangement).

## Execution Checklist
- **Current Queue**: [B85, R37, B13, R94, G63, G62]
- **Key Press**: K2 (Green)
- **Case**: BOTH_RIGHT (both Green cards in positions 4-6)
- **Action**: Swap left Green (position 5) to left end, right Green (position 6) to right end
- **Resulting Queue**: [G63, B85, R37, B13, R94, G62]

## Cautions
- Rules apply only when both cards are in the specified branch (BOTH_RIGHT).
- If cards are not in the expected positional relationship, no action is taken.
- Verify rule applicability when conditions change (e.g., card positions).