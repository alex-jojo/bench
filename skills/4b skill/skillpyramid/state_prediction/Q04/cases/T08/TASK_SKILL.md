# Predict K1 Both Left Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (Red) with case BOTH_LEFT, applying color-specific rearrangement rules based on card positions.

## Possible Strategies
1. Identify the color (Red) associated with K1.
2. Determine the branch (BOTH_LEFT) based on the positions of the two Red cards.
3. Apply the rearrangement rule for BOTH_LEFT: swap the Red cards with the two Green cards in positions 3-4 if they exist, or move the right Red card to the right end.

## Retrieved Lessons
- **color-driven-card-rearrangement**: Apply rules for BOTH_LEFT by swapping within the left half or moving the right card to the right end.
- **state-prediction-q04-h14**: Swap Red cards with Green cards in positions 3-4 when both Red cards are in the left half.
- **state-prediction-q04-h19**: Move the right Red card to the right end when both Red cards are in the left half.

## Execution Checklist
1. **Identify Red cards**: Check positions 1-3 for both Red cards (R41 and R73).
2. **Determine branch**: Confirm case is BOTH_LEFT.
3. **Apply rule**: Swap Red cards with Green cards in positions 3-4 (B78 and B69) or move the right Red card (R73) to the right end (position 6).

## Cautions
- Rule application depends on exact case-specific logic; assume consistent rules within the same key-case pair.
- If no Green cards exist in positions 3-4, move the right Red card to the right end.
- The queue must maintain the same six card IDs, but their positions may change based on the rule.

Current observations and environment feedback always override this skill.