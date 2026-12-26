# Predict Board State After G1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with a known pre-click value of 0, following glyph-specific transition rules.

## Possible Strategies
1. Verify the clicked cell (I) is a g1 glyph with pre-click value 0
2. Toggle the cell's state from 0→1 using the original board state
3. Apply g1 glyph transition rules (no neighbor changes for value=0)
4. Compute the new board state with simultaneous updates

## Retrieved Lessons
- **toggle-cell-state**: Flips clicked cell's state (0↔1) without affecting neighbors
- **state-prediction-p07-h08**: For g1 glyphs, value=0 requires no neighbor changes
- **state-prediction-p07-h19**: Glyph-specific rules must be applied after state inversion

## Execution Checklist
- Confirm clicked cell is I (row 3, column 3) with glyph g1
- Verify pre-click value is 0 (original board state: 010010010)
- Apply toggle-cell-state to flip I from 0→1
- Ensure no neighbor changes for g1 glyph with value=0
- Maintain simultaneous updates using original board state
- Clip boundary cells if necessary (not applicable for cell I)

## Cautions
- Always use the original board state for calculations
- Do not modify neighbors for g1 glyphs with pre-click value 0
- Ensure all changes are applied simultaneously
- Verify the clicked cell's coordinates match the glyph configuration

Current observations and environment feedback always override this skill.