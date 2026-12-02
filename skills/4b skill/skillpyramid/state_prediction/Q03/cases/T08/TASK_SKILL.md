# Predict K2 Press with R Color (BOTH_LEFT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (R color) with BOTH_LEFT case, based on color-specific rearrangement rules.

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Verify their positions match the BOTH_LEFT case (both in positions 1–3).
3. Apply the color-specific rearrangement rule for K2 (R) in BOTH_LEFT: swap the two R cards with the two cards in the right half (positions 5 and 6).
4. Predict the resulting queue after the swap.

## Retrieved Lessons
- **color-based-card-rearrangement**: Rearrange cards based on key color and positional rules.
- **state-prediction-q03-h03**: For K2 (R) in BOTH_LEFT, swap R cards with right half cards (positions 5 and 6).

## Execution Checklist
1. **Locate R cards**: Identify positions of R84 (position 2) and R16 (position 3).
2. **Verify BOTH_LEFT**: Both R cards are in positions 1–3.
3. **Swap with right half**: Swap R84 (position 2) with B11 (position 5), and R16 (position 3) with G9 (position 6).
4. **Predict queue**: New queue becomes [G53, B11, G9, B94, R84, R16].

## Cautions
- Assumes consistent rearrangement rules and no environmental changes between press and prediction.
- If the queue matches the goal state after the press, a terminal reward of 1 is achieved.
- The same key and case always use the same rearrangement rule.