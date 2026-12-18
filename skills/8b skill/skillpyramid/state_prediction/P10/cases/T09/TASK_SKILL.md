# Predict Next Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a button with glyph g2, applying glyph-specific transition rules based on the clicked cell's original value.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and original value (1)
2. Apply the glyph-specific transition rules using the original board state
3. Calculate new values for affected cells using neighbor_table based on (clicked, neighbor) pairs
4. Apply all changes simultaneously to the original board state

## Retrieved Lessons
- Use the toggle-clicked-cell skill to invert the clicked cell's value (0 ↔ 1)
- Apply glyph-specific neighbor rules for g2 when the clicked value is 1
- Maintain boundary handling by ignoring non-existent neighbors
- Use the original board state for all calculations

## Execution Checklist
- Confirm the clicked cell is F (row 2, column 3) with value 1
- Identify the glyph as g2
- Apply the transition rule for g2 when clicked value is 1:
  - Clicked cell (F) becomes 0
  - Neighbors E (value 1), G (value 0), and H (value 0) are updated based on neighbor_table
- Apply changes simultaneously using the original board state
- Ensure no unintended modifications to neighboring cells

## Cautions
- Glyph rules depend on the clicked cell's original value (1 in this case)
- Neighbor updates must use the pre-click state
- Apply all changes simultaneously to maintain consistency
- Boundary cells (A, D, G, I) have fewer neighbors and require special handling