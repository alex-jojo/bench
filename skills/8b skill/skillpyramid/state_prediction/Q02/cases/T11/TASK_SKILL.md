# Color-Based R Rearrangement for K3 (BOTH_LEFT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color R) when both R cards are in the left half (positions 1–3).

## Possible Strategies
1. Identify both R cards in the current queue.
2. Apply the BOTH_LEFT rule for K3: move the rightmost R card to the right half (position 6).
3. Adjust other cards to maintain queue order while preserving the target color's movement.

## Retrieved Lessons
- **color-based-card-rearrangement-rule**: BOTH_LEFT requires moving the rightmost card to the right half.
- **state-prediction-q02-h03**: For K3 in BOTH_LEFT, the rightmost R card is moved to position 6.
- **state-prediction-q02-h04**: K3 in BOTH_LEFT moves the rightmost R to the right end, shifting other cards left.

## Execution Checklist
- **Identify R positions**: Current queue has R81 (pos 1) and R72 (pos 3) → BOTH_LEFT.
- **Move rightmost R (R72) to position 6**: Shift cards from positions 4–6 left by one.
- **Resulting queue**: [R81, G24, G91, B1, B97, R72].

## Cautions
- Ensure no other rules (e.g., SPLIT or BOTH_RIGHT) apply to the same color.
- Verify the movement preserves the queue's order for non-target cards.
- This rule assumes consistent behavior for K3 in BOTH_LEFT cases.

Current observations and environment feedback always override this skill.