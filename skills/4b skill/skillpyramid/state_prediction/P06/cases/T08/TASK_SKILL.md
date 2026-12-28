# Glyph-Based State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-based cell with specific value and stencil effects.

## Possible Strategies
1. Identify the clicked cell's glyph and value.
2. Apply stencil-based neighbor transitions using glyph-specific rules.
3. Simultaneously update the board using the original state.

## Retrieved Lessons
- **glyph-driven-state-transition-management**: Applies glyph-specific rules to clicked cells, ensuring consistent behavior.
- **state-prediction-p06-h17**: Specifies that g1 (clicked cell is 0) flips the cell and affects down and right neighbors.

## Execution Checklist
1. **Confirm clicked cell's glyph and value**: Button E is glyph g1, value 0.
2. **Determine stencil-affected neighbors**: Down (H) and right (F).
3. **Apply glyph-specific transition rules**:
   - Clicked cell E (0 → 1).
   - Neighbors H (0 → 1) and F (1 → 0).
4. **Update the board using the original state**:
   - Original state: 1 0 0 0 0 1 1 0 1.
   - After click: 1 0 0 0 1 0 1 1 1.

## Cautions
- Assumes rules apply as described; actual effects depend on unprovided rule tables.
- No chained clicks or delayed updates.
- Boundary behavior is handled by clipping and ignoring out-of-bounds neighbors.