# State Transition with Glyph-Specific Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply glyph-specific state transitions after clicking a cell, updating the board state based on the clicked cell's value and glyph.

## Possible Strategies
1. Identify the clicked cell's glyph and value.
2. Apply glyph-specific neighbor rules using the original board state.
3. Update the board state simultaneously using the original board.

## Retrieved Lessons
- **cell-flip-base**: Flips the clicked cell's state (0 ↔ 1).
- **state-prediction-p12-h08**: Defines neighbor rules for glyph g3.
- **state-prediction-p12-h11**: Applies neighbor stencils for glyph g3.

## Execution Checklist
1. **Locate the clicked cell**: Button G (row 3, column 1) has glyph g3.
2. **Check clicked cell value**: Original value is 1.
3. **Apply glyph g3 rules**:
   - Clicked cell (G) is flipped from 1 → 0.
   - Neighbors are D (row 2, column 1) and H (row 3, column 2).
   - For g3, if clicked is 1 and neighbor is 1 → neighbor remains 1.
4. **Update board state**:
   - G becomes 0.
   - D and H remain 1.
   - Other cells unchanged.

## Cautions
- Ensure neighbor stencils respect board boundaries.
- Apply rules only to valid neighbors.
- Boundary conditions (out-of-bounds neighbors) are ignored.

Current observations and environment feedback always override this skill.