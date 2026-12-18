# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific transition rules to a clicked cell, using the original board state for simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph (g1/g2/g3) and its original value
2. Apply glyph-specific transition rules using the original board state
3. Calculate neighbor updates based on clicked value and neighbor values
4. Generate new board state with simultaneous updates

## Retrieved Lessons
- Use the `toggle-clicked-cell` skill for value inversion
- Apply glyph-specific neighbor rules from `state-prediction-p10-h20`
- Maintain boundary handling from `state-prediction-p10-h14`
- Ensure simultaneous updates using original board state values

## Execution Checklist
1. Confirm clicked cell is D (row 2, column 1) with glyph g1
2. Verify original value is 0 (as per "board before click: 101011110")
3. Apply g1 transition rules for clicked value 0:
   - Clicked cell (D) becomes 1 (0 → 1)
   - Affected neighbors: B (up), E (right), H (down-left)
4. Calculate neighbor updates using original values:
   - B (original 0) with clicked 0 → 0 (00 → 0)
   - E (original 1) with clicked 0 → 0 (01 → 0)
   - H (original 1) with clicked 0 → 0 (01 → 0)
5. Keep all other cells unchanged (A=1, C=1, F=1, G=1, I=0)
6. Generate new board state: 101100100

## Cautions
- Ensure all updates use original board state values
- Verify stencil patterns for compound neighbor effects
- Account for boundary clipping (D has 3 neighbors: B, E, H)
- Confirm no chained updates or neighbor-dependent rules are triggered

Current observations and environment feedback always override this skill.