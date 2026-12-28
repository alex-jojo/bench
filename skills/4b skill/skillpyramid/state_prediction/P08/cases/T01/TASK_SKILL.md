# Predict Board After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with value 1, applying transition rules for glyph g3 and neighbor updates.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and its current value (1).
2. Apply the transition rule for glyph g3: flip the clicked cell's value (1 → 0).
3. Compute neighbor updates based on the stencil and neighbor_table, ensuring no changes to adjacent cells.

## Retrieved Lessons
- **cell-flip-atomic**: Flips the clicked cell's value (0↔1) without modifying neighboring cells.
- **state-prediction-p08-h20**: Glyphs g1, g2, and g3 all flip the clicked cell's value independently of neighbors.
- **state-prediction-p08-h08**: No neighbor changes were observed in any trajectories, implying no neighbor effects for glyph g3.

## Execution Checklist
1. **Identify the clicked cell**: Button F (row 2, column 3) has glyph g3.
2. **Check the clicked cell's value**: Before click, F is 1.
3. **Apply the flip operation**: Clicking g3 with value 1 flips it to 0.
4. **Verify neighbor rules**: No neighbor changes are applied (clipped at boundaries, no chained clicks).

## Cautions
- Exact stencil and neighbor_table definitions for glyph g3 must be applied as per the problem's rules, not assumed.
- The terminal reward confirms rules apply independently of the goal.
- No neighbor-based rules (e.g., `up_right_down`) are applied for glyph g3 in this scenario.

Current observations and environment feedback always override this skill.