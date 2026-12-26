# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with a specific glyph and value, applying glyph-specific transition rules to determine the resulting state.

## Possible Strategies
1. Confirm the clicked cell's glyph and value from the observation
2. Toggle the clicked cell's state using the toggle-cell-state skill
3. Apply glyph-specific transition rules to neighboring cells based on the original board state
4. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **toggle-cell-state**: Provides the foundation for state inversion operations
- **state-prediction-p07-h06**: Specifies glyph-specific transition rules for g1, g2, and g3
- **state-prediction-p07-h08**: Defines neighbor interaction patterns for different glyphs

## Execution Checklist
1. **Verify Glyph and Value**: Confirm the clicked cell (F) has glyph g2 and value 1
2. **Toggle Clicked Cell**: 
   - Apply toggle-cell-state to F (original value 1 → new value 0)
3. **Apply Glyph-Specific Rules**:
   - For **g2** with value 1: 
     - Toggle cell to the right (I, column 3 → column 4 is out of bounds, so no change)
     - Toggle cell below (I, row 2 → row 3, column 3)
4. **Simultaneous Updates**:
   - Apply all changes based on the original board state (010111111)
5. **Boundary Clipping**:
   - Ignore out-of-bounds neighbors (right of F is invalid)

## Cautions
- Transition rules depend on the clicked cell's original value (0/1)
- Neighboring cells' glyphs determine their transformation rules
- All changes must use the original board state, not intermediate states
- Boundary clipping must be applied to avoid invalid indices

Current observations and environment feedback always override this skill.