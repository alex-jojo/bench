# Predict Board State for P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g1 and value 1 using glyph-specific transition rules.

## Possible Strategies
1. Confirm clicked cell (F) has glyph g1 and value 1
2. Apply g1 transition rules for value 1: toggle cell itself (no right neighbor)
3. Compute new board state using original values

## Retrieved Lessons
- **state-prediction-p05-h07**: For g1, value 1 toggles the cell to the right (if exists). Since F is column 3, only the cell itself is toggled.
- **state-prediction-p05-h17**: For g1, value 1 toggles the cell and the cell below. However, this conflicts with h07's rule for right neighbor toggling.
- **state-prediction-p05-h12**: Board updates must use original state and preserve neighbors.

## Execution Checklist
1. **Verify Glyph**: Confirm clicked cell F has glyph g1
2. **Check Value**: Confirm clicked cell value is 1
3. **Apply Rule**: 
   - For g1 value 1: Toggle cell itself (no right neighbor)
4. **Simultaneous Update**: Apply changes using original board state
5. **Boundary Handling**: Clip at board edges (no right neighbor for column 3)

## Cautions
- **Rule Ambiguity**: Conflicting rules for g1 value 1 between h07 (right neighbor) and h17 (below neighbor). Use h07's right neighbor rule since it matches the clicked cell's column position.
- **Boundary Effects**: Ensure no unintended modifications to other cells or glyphs.
- **Original State**: Always use the board state before the click for calculations.

Current observations and environment feedback always override this skill.