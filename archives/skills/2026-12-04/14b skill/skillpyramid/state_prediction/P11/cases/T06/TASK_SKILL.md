# Predict Glyph Transition for Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific glyph-cell (g1, g2, or g3) with a known value (0 or 1) based on observed glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and value from the initial board state.
2. Apply glyph-specific transition rules:
   - **g1**: Toggle self when value is 1; toggle self and cell below when value is 0 (if in bounds).
   - **g2**: Toggle self unconditionally (0 ↔ 1), and toggle cell to the right if value is 0 (if in bounds).
   - **g3**: Toggle self unconditionally (0 ↔ 1), and toggle cell to the right if value is 0 (if in bounds).
3. Apply changes simultaneously using the original board state.
4. Clip changes at grid boundaries and avoid chained clicks.

## Retrieved Lessons
- **cell-toggle**: Core operation to toggle a cell's value (0 ↔ 1) without affecting neighbors.
- **state-prediction-p11-h14**: Confirmed that clicking a g2 cell with value 0 toggles the cell and the cell to the right (if in bounds).
- **state-prediction-p11-h13**: Clarified that g2 cells toggle unconditionally, but neighbor effects depend on value and position.

## Execution Checklist
1. **Identify the clicked cell** (button C, row 1, column 3) and its value (0).
2. **Determine the glyph** (g2) and apply the rule:
   - Clicking a **g2 cell with value 0** toggles the cell itself and the cell to the right (if in bounds).
3. **Check boundaries**: Since column 3 is the rightmost column, no cell to the right exists. Only toggle the clicked cell (C).
4. **Apply changes simultaneously** using the original board state:
   - Original board: `000011010` → Cells: A=0, B=0, C=0, D=0, E=1, F=1, G=0, H=1, I=0.
   - After toggle: C=1, others unchanged.
5. **Compute new board state**: `001011010`.

## Cautions
- **g2 and g1 neighbor effects** are conditional on the clicked value and position; ensure boundary clipping.
- **Unobserved cases**: Rules for g2/g1 when value is 1 or for g3 when value is 0 are untested and should not be assumed.
- **Simultaneous updates**: Always apply changes using the original board state to avoid chained effects.

Current observations and environment feedback always override this skill.