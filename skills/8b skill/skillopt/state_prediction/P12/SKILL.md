

## Glyph Transition Rules

### g1
- **0 Click**: Flip cell to 1; no neighbor changes
- **1 Click**: Flip cell to 0; no neighbor changes

### g2
- **0 Click**: Flip cell to 1; flip up neighbor (if exists)
- **1 Click**: Flip cell to 0; flip left, up, and down neighbors (if exist)

### g3
- **0 Click**: Flip cell to 1; no neighbor changes
- **1 Click**: Flip cell to 0; no neighbor changes

**Neighbor Table Application**: For each neighbor, use neighbor_table_00_01_10_11 based on original clicked value (before flip) and neighbor's original value. Entries determine final neighbor value.

## Neighbor Table Constraints
- neighbor_table_00_01_10_11 must be read in order (clicked, neighbor) = 00, 01, 10, 11
- All updates apply to original board state simultaneously
- Clip at board boundaries; unchanged cells retain original values
- Neighbor directions: up=previous row, down=next row, left=previous column, right=next column

## Click Budget Enforcement
- Terminal reward 0 if click_budget reaches 0 without matching goal_colors
- No intermediate rewards; only final state determines outcome
