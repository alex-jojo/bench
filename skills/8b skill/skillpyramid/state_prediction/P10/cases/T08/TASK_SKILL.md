# Predict Board State After Cell Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state transition after clicking a cell with a specific glyph and initial value, applying glyph-specific rules and simultaneous updates.

## Possible Strategies
1. Verify the clicked cell's initial value (0/1) using the original board state
2. Apply glyph-specific transition rules for g2: toggle the clicked cell and the right neighbor if not on the right edge
3. Calculate neighbor cell modifications based on position and glyph rules
4. Generate the new board state with simultaneous updates using the original state

## Retrieved Lessons
- **toggle-cell-value**: Base value inversion operation (0 ↔ 1) for the clicked cell
- **state-prediction-p10-h18**: Glyph-specific rules for g2 require toggling the cell and right neighbor (if not on right edge)
- **state-prediction-p10-h11**: Maintain original neighbor interaction rules from observed trajectories

## Execution Checklist
1. **Confirm clicked cell properties**:
   - Cell: G (row 3, column 1)
   - Glyph: g2
   - Initial value: 0
2. **Apply glyph-specific rules**:
   - Since G is not on the right edge (column 1), toggle G and the right neighbor (H)
3. **Calculate state changes**:
   - Original values: G=0, H=1
   - New values: G=1 (toggled from 0), H=0 (toggled from 1)
4. **Generate new board state**:
   - Keep all cells unchanged except G and H
   - New state: 010011101 (A=0, B=1, C=0, D=0, E=1, F=1, G=1, H=0, I=1)

## Cautions
- Assumes glyph rules are value-agnostic for neighbor interactions
- Requires original state for simultaneous updates
- No chained clicks or boundary wrap-around
- Rules for g2 when the cell is 0 may differ from observed patterns