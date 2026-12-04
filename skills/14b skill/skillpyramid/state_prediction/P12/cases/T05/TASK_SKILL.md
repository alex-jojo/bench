# Predict Board State for Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell with a given glyph and value in instance P12, applying glyph-specific transition rules with simultaneous updates.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on the cell's value before the click, using simultaneous updates on the original board state.

## Retrieved Lessons
- **cell-toggle**: Provides base mechanism for value inversion operations (toggles clicked cell's value between 0 and 1).
- **state-prediction-p12-h11**: Contains glyph-specific transition rules for P12 (g1, g2, g3).
- **state-prediction-p12-h12**: Demonstrates handling of cell toggling with boundary constraints.

## Execution Checklist
1. **Identify the clicked cell's glyph and value** (from the initial observation: glyph g1, value 1 at position I).
2. **Apply the base cell toggle** via [reuse skill: cell-toggle | when: cell click | provides: base value inversion] to the clicked cell (I, value 1 → 0).
3. **Determine glyph-specific effects**:
   - **For g1**: 
     - If the cell is 1, flip the cell below (row+1, same column) if it exists. 
     - Since the clicked cell is at row 3 (bottom row), there is no cell below. 
     - **No additional neighbor modifications** are applied.
4. **Clip changes at board boundaries** (no out-of-bounds modifications).
5. **Apply all changes simultaneously** using the original board state (110111011).

## Cautions
- Transition rules for g1 are inferred from inconsistent evidence (some observations show flipping the cell below, others show self-only toggle). Current implementation assumes self-only toggle for g1 when no cell below exists.
- Ensure simultaneous updates using the original board state values to avoid chained clicks.
- Boundary clipping must be strictly enforced for edge cells (e.g., row 3, column 3 has no cell below).

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: cell-toggle | when: the workflow needs cell-toggle | provides: Toggle the clicked cell's value between 0 and 1]