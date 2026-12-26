# Predict Board State for P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (E) with glyph g3 on instance P07, following glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific toggle rules for g3: when a g3 cell with value 1 is clicked, toggle itself and the cell to its left (if within bounds). Use original board state for simultaneous updates.

## Retrieved Lessons
- **cell-self-toggle**: Provides base mechanism for toggling a single cell's value (0↔1) without affecting neighbors. Used as fallback when no neighbor interactions are required.
- **state-prediction-p07-h16**: Confirms that clicking a g3 cell with value 1 toggles itself and the cell to its left. Evidence from trajectory steps shows this pattern (e.g., clicking B:1→0 toggled A and B).

## Execution Checklist
1. **Verify clicked cell value**: Confirm the clicked cell (E) has value 1 from the initial observation.
2. **Identify glyph-specific rule**: For g3 with value 1, toggle itself and the cell to its left (D).
3. **Apply changes to original board**:
   - Original board: `110011100` (A=1, B=1, C=0, D=0, E=1, F=1, G=1, H=0, I=0)
   - Toggle D (0→1) and E (1→0)
4. **Clip at board boundaries**: No left neighbor for column 1, but D is column 1 (valid).
5. **Generate new board state**: `110101100`

## Cautions
- Transition rules for g3 when value is 1 involve neighbor changes not captured by `cell-self-toggle` alone. Always check for left neighbor existence.
- Ensure simultaneous updates use original board state (not intermediate values).

Current observations and environment feedback always override this skill.