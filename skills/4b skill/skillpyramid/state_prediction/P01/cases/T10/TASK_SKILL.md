# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g3, considering cell flips and neighbor modifications based on the glyph and original cell values.

## Possible Strategies
1. Identify the clicked cell (B) and confirm its glyph (g3).
2. Check the clicked cell's original value (1).
3. Apply flip-cell logic for g3, flipping the clicked cell and modifying affected neighbors.
4. Update neighbors using the glyph-specific rules and neighbor_table_00_01_10_11.

## Retrieved Lessons
- **flip-cell**: Flips the clicked cell and applies neighbor modifications based on the glyph and original values.
- **state-prediction-p01-h03**: Applies glyph-specific state transitions for g1, g2, and g3.
- **state-prediction-p01-h19**: Handles glyph g3 by delegating to flip-cell for core flipping logic.

## Execution Checklist
1. **Identify the clicked cell**: Button B (row 1, column 2) has glyph g3.
2. **Check the clicked cell's original value**: 1 (from the initial state "010010111").
3. **Flip the clicked cell**: Change B from 1 to 0.
4. **Apply neighbor modifications for g3**:
   - **Affected neighbors**: Up (invalid, clipped) and left (A).
   - **Left neighbor (A)**: Original value 0. Using neighbor_table_00_01_10_11 with (clicked=1, neighbor=0) → 10 → final value 1.
5. **Update the board**: Simultaneously apply all changes using the original state before the click.

## Cautions
- No executable commands are generated as the action_space is empty.
- Assumes the neighbor_table_00_01_10_11 is applied as per the glyph-specific rules.
- Board boundaries are clipped; invalid neighbors are ignored.
- All changes are applied simultaneously using the original board state.

Current observations and environment feedback always override this skill.