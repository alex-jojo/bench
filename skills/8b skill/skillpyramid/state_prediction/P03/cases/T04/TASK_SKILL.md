# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-specific cell using transition rules that depend on the clicked cell's value and glyph type.

## Possible Strategies
1. Identify the clicked cell's glyph and pre-click value from the original board state
2. Apply glyph-specific transition rules using atomic toggle operations
3. Calculate new cell values using neighbor interaction patterns defined in the rule tables
4. Construct the post-click board state by applying changes simultaneously to all cells

## Retrieved Lessons
- **Glyph-specific rules**: Each glyph (g1, g2, g3) has distinct transition rules that define how clicking affects the cell and its neighbors
- **Neighbor interactions**: Clicking a cell may affect specific neighbors based on the glyph type and the clicked cell's pre-click value
- **Simultaneous updates**: All changes must be calculated using the original board state before any clicks
- **Boundary clipping**: Neighbors outside the board boundaries are ignored

## Execution Checklist
1. **Identify Glyph**: Confirm the clicked cell (D) has glyph g3
2. **Pre-click Value**: Verify the clicked cell's value is 0
3. **Apply Rule**: 
   - For **g3** with pre-click value 0: 
     - Toggle the clicked cell itself (D)
     - Check for neighbor interactions (no valid neighbors for D's position)
4. **Construct New State**: 
   - Update cell D from 0 → 1
   - Leave all other cells unchanged
5. **Validate**: Confirm the new state matches the original board state with only cell D toggled

## Cautions
- Assumes glyph-specific rules are fully defined for all cases
- Requires exact neighbor interaction patterns from rule tables
- Boundary clipping must be applied when checking neighbors
- No chained clicks or intermediate rewards are considered

Current observations and environment feedback always override this skill.