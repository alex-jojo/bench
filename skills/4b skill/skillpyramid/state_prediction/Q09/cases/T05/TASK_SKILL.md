# Key-Driven Color-Position Rearrangement 

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color R and position case BOTH_RIGHT.

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Confirm they are in the RIGHT_HALF (positions 4-6).
3. Apply the rule: BOTH_RIGHT → move to LEFT_HALF (positions 1-3).
4. Simulate the rearrangement by swapping R cards with left-half cards.

## Retrieved Lessons
- **BOTH_RIGHT → LEFT_HALF**: When both R cards are in the right half, pressing K1 moves them to the left half (state-prediction-q09-h09, state-prediction-q09-h13).
- **Color-specific movement**: Only R cards are affected by K1 press (key-driven-color-position-rearrangement).
- **Position case logic**: BOTH_RIGHT requires moving to LEFT_HALF (state-prediction-q09-h09).

## Execution Checklist
1. **Identify R cards**: Current queue has R98 (pos 4) and R31 (pos 5).
2. **Confirm position case**: Both R cards are in RIGHT_HALF (positions 4-6).
3. **Apply rule**: Move R cards to LEFT_HALF (positions 1-3).
4. **Simulate rearrangement**: 
   - Swap R98 and R31 with left-half cards (G71, G80, B46).
   - Result: R98 and R31 occupy positions 1 and 2; B46 remains in position 3.
   - Right half becomes G71, G80, B83.

## Cautions
- Position case rules are instance-specific; verify alignment with inspection_colors.
- Color identification must match the inspection_colors map (R for K1).
- The queue remains consistent with color-position logic; no other cards are moved.