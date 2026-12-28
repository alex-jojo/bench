# Predict Board After g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply glyph-specific state transitions for g1 with a clicked cell value of 0, updating the board state according to the rules.

## Possible Strategies
1. Identify the clicked cell (F) and confirm its glyph (g1) and value (0).
2. Apply the base cell flip operation to toggle the clicked cell.
3. Determine affected neighbors (up, down, left) and apply glyph-specific neighbor rules.
4. Compute the final board state using the original values and neighbor_table_00_01_10_11.

## Retrieved Lessons
- **cell-flip-base**: Flips the clicked cell's state (0 ↔ 1).
- **state-prediction-p12-h09**: Applies glyph-specific neighbor rules for g1.
- **state-prediction-p12-h08**: Defines neighbor effects for g1 when the clicked cell is 1.

## Execution Checklist
1. **Locate clicked cell**: F (row 2, column 3) with glyph g1 and value 0.
2. **Flip clicked cell**: Toggle F from 0 → 1.
3. **Determine neighbors**:
   - Up: C (row 1, column 3) → original value 1.
   - Down: I (row 3, column 3) → original value 1.
   - Left: E (row 2, column 2) → original value 1.
4. **Apply neighbor rules for g1 with clicked value 0**:
   - For each neighbor with original value 1, flip to 0.
5. **Update board state**:
   - C → 0, E → 0, I → 0.
   - Final board: 0 1 0 1 0 1 1 0 0.

## Cautions
- Assumes neighbor_table_00_01_10_11 rules for g1 with value 0.
- Boundary conditions (e.g., no right neighbor) are ignored.
- The base flip operation does not modify neighbors directly.
- Glyph-specific rules handle neighbor effects (e.g., g1 affects up, down, and left neighbors).
- Current observations and environment feedback always override this skill.