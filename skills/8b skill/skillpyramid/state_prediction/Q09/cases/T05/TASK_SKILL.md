# Color-Specific Rearrangement for K1 (R) in BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply color-specific rearrangement rules for K1 (Red) when both cards are in the right half (positions 4-6) to predict the next queue state.

## Possible Strategies
1. Confirm both R cards are in positions 4-6 (BOTH_RIGHT case).
2. Apply the standardized movement rule for K1 (R) in BOTH_RIGHT scenarios.

## Retrieved Lessons
- **position-based-rearrangement**: Use case detection to identify position cases (split, both-left, both-right) and apply standardized movement rules.
- **state-prediction-q09-h16**: For K1 (R), in BOTH_LEFT case, move the right R card to the right half. In SPLIT case, move both R cards right by one position.
- **state-prediction-q09-h20**: For K1 (R) in SPLIT case, move the left R card one position right. For BOTH_RIGHT, move the left R card to the left half.

## Execution Checklist
1. **Verify Position Case**: Confirm both R cards are in positions 4-6 (current queue: R98 at 4, R31 at 5).
2. **Apply Rule for BOTH_RIGHT**: Move the left R card (position 4) to the left half (position 3), swapping with the card at position 3 (B46).
3. **Generate Next State**: 
   - Original queue: [G71, G80, B46, R98, R31, B83]
   - After moving R98 to position 3: [G71, G80, R98, B46, R31, B83]

## Cautions
- Assumes consistent rule application for K1 (R) in BOTH_RIGHT scenarios.
- Requires accurate position case identification to avoid incorrect movements.
- Actions that leave the queue unchanged still cost an action, but this case involves a swap.
Current observations and environment feedback always override this skill.