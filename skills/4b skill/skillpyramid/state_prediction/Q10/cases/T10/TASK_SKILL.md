# Predict K3 Press with R Color in BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with color R in BOTH_LEFT position case.

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Apply the BOTH_LEFT rule for K3 (R) by moving both R cards to the left half (positions 1–3).
3. Swap the R cards if they are in the left half to ensure they are in the correct positions.

## Retrieved Lessons
- **BOTH_LEFT Rule**: When both R cards are in the left half, they are moved to the front (positions 1–2) by swapping adjacent positions if possible.
- **Color-Specific Swap**: K3 (R) swaps the two R cards based on their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
- **Position-Driven Rearrangement**: Cards in the same half are shifted to the opposite half; split cards are directly swapped.

## Execution Checklist
1. **Identify R Cards**: Check the current queue for the two R cards. In the initial queue, R30 is at position 2 and R17 is at position 3.
2. **Apply BOTH_LEFT Rule**: Since both R cards are in the left half (positions 1–3), swap them to move them to the front (positions 1–2).
3. **Predict New Queue**: After swapping, the R cards will be at positions 1 and 2, with the rest of the queue adjusted accordingly.

## Cautions
- **Position Interpretation**: Ensure the R cards are correctly identified as being in the left half (positions 1–3).
- **Swap Mechanics**: The exact movement of cards depends on the specific rules for BOTH_LEFT, which may involve adjacent swaps.
- **Environment Feedback**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.