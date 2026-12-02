# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a click by applying glyph-specific transition rules using the original board state.

## Possible Strategies
1. Confirm the clicked cell's glyph (g3) and original value (1)
2. Apply transition rules for g3 when the cell is 1
3. Calculate the new board state by updating affected cells

## Retrieved Lessons
- **Glyph-specific rules**: For g3 with value 1, toggle the clicked cell (using toggle-cell-state) and its left neighbor
- **Simultaneous updates**: Apply all changes based on the original board state before the click
- **Boundary clipping**: Ignore out-of-bounds neighbors

## Execution Checklist
1. **Verify clicked cell**: Confirm cell E (row 2, column 2) has glyph g3 and value 1
2. **Apply base toggle**: [reuse skill: toggle-cell-state | when: cell is clicked | provides: state inversion] to toggle cell E
3. **Process g3 rule**: Since value was 1, toggle the left neighbor (cell D)
4. **Calculate new state**:
   - Original state: 110011100
   - After toggling E (self) and D (left):
     - E: 1 → 0
     - D: 0 → 1
   - Final state: 110101100

## Cautions
- Ensure rules are applied to the original board state, not the modified one
- Verify glyph-specific behavior for value-dependent transitions
- Handle boundary cases where neighbors may not exist
Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: toggle-cell-state | when: the workflow needs toggle-cell-state | provides: Toggles the clicked cell's state (0 ↔ 1) without affecting neighbors]