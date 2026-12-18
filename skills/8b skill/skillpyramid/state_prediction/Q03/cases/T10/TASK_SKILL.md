# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 when both R cards are in the left half (positions 1-3).

## Possible Strategies
1. Confirm K2's inspection color is R
2. Verify both R cards are in positions 1-3 (BOTH_LEFT)
3. Apply rearrangement rule for R color with BOTH_LEFT case
4. Predict resulting queue configuration

## Retrieved Lessons
- **color-position-based-rearrangement-schema**: For K2 (R) in BOTH_LEFT, shift both cards right by one position.
- **state-prediction-q03-h12**: K2 in BOTH_LEFT involves shifting R cards right, while preserving other card positions.
- **state-prediction-q03-h16**: K2 in BOTH_LEFT requires incremental rightward movement of R cards.

## Execution Checklist
1. **Verify Color**: Confirm K2's color is R (inspection_colors["K2"] == "R")
2. **Position Check**: Ensure both R cards are in positions 1-3 (BOTH_LEFT)
   - Current queue: R5 (pos1), R56 (pos2), B41 (pos3), B86 (pos4), G73 (pos5), G33 (pos6)
   - R cards are in positions 1-2 → BOTH_LEFT
3. **Apply Rule**: Shift both R cards right by one position
   - R5 (pos1) → pos2
   - R56 (pos2) → pos3
4. **Construct New Queue**:
   - Original positions: [R5, R56, B41, B86, G73, G33]
   - After shift: [B41, R5, R56, B86, G73, G33]

## Cautions
- Assumes consistent rule application for same key/case pairs
- Requires accurate position case identification
- No evidence for edge cases (e.g., R cards in positions 1-3 with other card interactions)

Current observations and environment feedback always override this skill.