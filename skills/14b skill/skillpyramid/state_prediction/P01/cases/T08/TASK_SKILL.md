# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with a known glyph and value in a 3x3 grid, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and original value.
2. Apply the glyph-specific rule to determine which cells to flip.
3. Update the board state using the original values for all changes.

## Retrieved Lessons
- **state-prediction-p01-h18**: For glyph **g2**, clicking **always flips the clicked cell and its right neighbor** (if within bounds). This applies regardless of the clicked cell's original value (0 or 1).
- **state-prediction-p01-h16**: Confirms that for **g2**, clicking a **1** flips the cell and its right neighbor. This aligns with the rule from h18.

## Execution Checklist
1. **Locate the clicked cell** (E, row 2, column 2) and confirm its glyph (g2) and original value (1).
2. **Apply the g2 rule**: Flip the clicked cell (E) and its right neighbor (F).
3. **Use original values** for all updates:
   - Original E: 1 → 0
   - Original F: 0 → 1
4. **Clip at boundaries**: F is in column 3 (last column), so flipping is valid.
5. **Generate the final board state** using original values for all other cells.

## Cautions
- Assumes the **g2 rule** from state-prediction-p01-h18 is correct, as it is the most detailed and consistent with observed evidence.
- No evidence for **chained effects** or **boundary cases** (e.g., clicking g2 in column 3) is provided, but this case is valid.
- If **neighbor_table** or **stencil** rules were provided, they would override this logic.

Current observations and environment feedback always override this skill.