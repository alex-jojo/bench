# Key-Color-Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with inspection color R and positional case BOTH_LEFT.

## Possible Strategies
1. Identify the color (R) assigned to K3.
2. Locate both R cards in the current queue (positions 1 and 2).
3. Verify the positional case (BOTH_LEFT) as both R cards are in the left half (positions 1–3).
4. Apply the rearrangement rule for K3/BOTH_LEFT: move both R cards to the right half (positions 4–6).
5. Predict the resulting queue state.

## Retrieved Lessons
- **key-color-position-rearrangement**: Rearrange cards based on color and positional state (BOTH_LEFT → move to right half).
- **state-prediction-q06-h19**: For K3, BOTH_LEFT moves cards to the front of the right half.
- **state-prediction-q06-h07**: K3 swaps R cards when in SPLIT, but moves them to the right half when in BOTH_LEFT.

## Execution Checklist
1. **Confirm inspection color**: K3 → R.
2. **Locate R cards**: R15 (pos 1), R39 (pos 2).
3. **Verify positional case**: Both R cards in positions 1–3 → BOTH_LEFT.
4. **Apply rule**: Move both R cards to the right half (positions 4–6).
5. **Rearrange queue**: 
   - Left half (positions 1–3): B78, G99, B25.
   - Right half (positions 4–6): R15, R39, G55.

## Cautions
- Assumes consistent rearrangement rules across presses.
- Environmental feedback may override predicted outcomes.
- If the queue remains unchanged, the action still costs one budget.