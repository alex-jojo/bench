# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph on a 3x3 grid with specific initial conditions.

## Possible Strategies
1. Identify the glyph (g2) of the clicked cell (F).
2. Check the clicked cell's value (1) before the click.
3. Apply the transition rules for g2, specifically flipping the cell and its down neighbor.
4. Simultaneously update all affected cells using the original board state.

## Retrieved Lessons
- **state-transition-management-glyphs**: Glyph-specific rules for g1, g2, and g3.
- **state-prediction-p04-h08**: Rules for g2, including flipping the cell and down neighbor when the cell is 1.
- **state-prediction-p04-h03**: Rules for g2, affecting right neighbor when the cell is 1, but clipped at boundaries.

## Execution Checklist
1. **Confirm the clicked cell (F)** and its value (1).
2. **Retrieve transition rules for g2**: When the cell is 1, flip the cell and its down neighbor.
3. **Determine affected neighbors**: Down neighbor is I (row 3, column 3).
4. **Apply neighbor_table_00_01_10_11**: For (clicked=1, neighbor=1), the neighbor flips to 0.
5. **Generate the updated board state** using the original board state before the click.

## Cautions
- Rules depend on the clicked cell's value (1 in this case) and the specific stencil (down neighbor for g2).
- Ensure simultaneous updates using the original board state, not intermediate changes.
- Boundary conditions (e.g., out-of-bounds neighbors) are respected by clipping.

Current observations and environment feedback always override this skill.