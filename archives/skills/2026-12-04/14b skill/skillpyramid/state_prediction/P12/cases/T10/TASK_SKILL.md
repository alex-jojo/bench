# Predict Glyph State Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state changes after clicking a cell with a specific glyph (g1, g2, or g3) in Instance P12, considering value-dependent transition rules and boundary constraints.

## Possible Strategies
1. Identify the clicked cell's glyph type and its value (0 or 1)
2. Apply the glyph-specific transition rule using the cell-toggle operation
3. Update neighboring cells if required by the glyph rule
4. Apply all changes simultaneously using the original board state
5. Clip changes at board boundaries (no wrap-around)

## Retrieved Lessons
- **cell-toggle**: Fundamental operation to flip a cell's value between 0 and 1
- **state-prediction-p12-h11**: Glyph-specific rules for g1, g2, and g3
- **state-prediction-p12-h12**: Boundary clipping and simultaneous update logic

## Execution Checklist
1. Parse the initial board state: "010010001" → [A=0, B=1, C=0, D=0, E=1, F=0, G=0, H=0, I=1]
2. Identify the clicked cell: H (row 3, column 2) with value 0
3. Apply glyph-specific rule for g3:
   - Toggle the clicked cell's value (0 → 1) using [reuse skill: cell-toggle]
   - No neighbor modifications for g3 (as per state-prediction-p12-h12 and state-prediction-p12-h13)
4. Apply changes simultaneously using original board state
5. Clip at boundaries (no out-of-bounds modifications)
6. Generate new board state: "010010011" (H changes from 0 to 1, all others unchanged)

## Cautions
- Only the clicked cell is modified for g3 (no neighbor effects)
- Rules apply simultaneously using original state (no chained reactions)
- Assumes accurate initial state parsing and no unobserved glyph behaviors
- Boundary conditions are respected (no wrap-around)

Current observations and environment feedback always override this skill.