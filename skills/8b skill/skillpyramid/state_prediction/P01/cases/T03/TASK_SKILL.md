# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1, applying glyph-specific transition rules using the original board state

## Possible Strategies
1. Confirm the clicked cell (F) has glyph g2 and value 1
2. Apply g2's transition rules using original board state
3. Calculate affected cells' new values based on neighbor interactions

## Retrieved Lessons
- **Base Toggle Operation**: Use [toggle-clicked-cell] to flip the clicked cell's value (0↔1)
- **Glyph-Specific Rules**: For g2, clicking a 1 toggles the cell and its right neighbor if it exists
- **Boundary Handling**: Cells at edges cannot toggle non-existent neighbors
- **Original State Requirement**: All updates must use the board state before any changes

## Execution Checklist
1. **Identify Clicked Cell**: Confirm button F (row 2, column 3) has glyph g2 and value 1
2. **Apply Base Toggle**: Flip F's value from 1 to 0 using original board state
3. **Check Neighbor Rules**: Since F is in column 3 (rightmost), no right neighbor exists
4. **Apply Changes Simultaneously**: Only update F's value (0↔1)
5. **Verify Result**: New board state should be 011001001

## Cautions
- **Boundary Handling**: F's right neighbor doesn't exist, so only the cell itself is toggled
- **Original State Dependency**: All calculations must use the board state before the click
- **No Chained Effects**: Only the clicked cell is modified; no additional neighbor interactions

Current observations and environment feedback always override this skill.