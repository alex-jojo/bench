# Glyph Transition Prediction for P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g1, applying state-dependent toggle rules and boundary clipping.

## Possible Strategies
1. Confirm clicked cell (F) has glyph g1 and pre-click value 0
2. Apply g1 transition rules for 0 state: toggle itself and the cell below (I)
3. Calculate new states for affected cells using original board configuration
4. Preserve unmodified cells and enforce boundary clipping

## Retrieved Lessons
- g1 0-state toggles itself and the cell below (if exists)
- All changes must use the original board state
- Boundary cells only affect valid neighbors

## Execution Checklist
- Verify clicked cell (F) has glyph g1 and pre-click value 0
- Identify cell below F (I) as target neighbor
- Toggle F (0→1) and I (1→0) using original values
- Keep all other cells unchanged (A=0, B=1, C=1, D=1, E=1, G=1, H=0)
- Confirm final state: 0 1 1 1 1 1 1 0 0

## Cautions
- Ensure boundary clipping prevents invalid neighbor toggles
- Maintain original state for all calculations
- No chained clicks or diagonal interactions