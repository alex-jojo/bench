# Predict G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking cell E (glyph g2, original value 1) using glyph-specific transition rules and neighbor modifications.

## Possible Strategies
1. Confirm the clicked cell is E (row 2, column 2) with glyph g2 and original value 1.
2. Apply the flip-cell operation to toggle the cell and modify neighbors based on g2's rules.
3. Use the neighbor_table_00_01_10_11 to determine neighbor updates based on (clicked=1, neighbor's original value).

## Retrieved Lessons
- **flip-cell**: Handles core flipping and neighbor logic for glyph g2.
- **state-prediction-p01-h19**: Delegates to flip-cell for glyph-specific rule application.

## Execution Checklist
1. **Verify clicked cell**: Confirm cell E is at row 2, column 2 with glyph g2 and original value 1.
2. **Apply flip-cell**:
   - Flip cell E from 1 → 0.
   - For neighbors (right: F, down: G), apply neighbor_table_00_01_10_11 using (clicked=1, neighbor's original value).
3. **Update board**:
   - Use original board state (001110110) for simultaneous updates.
   - Clip at boundaries, ignore out-of-range cells.
   - Do not chain clicks.

## Cautions
- Neighbor_table_00_01_10_11 values are determined by the flip-cell implementation.
- Ensure no chained clicks are triggered.
- Current observations override skill logic.

Current observations and environment feedback always override this skill.