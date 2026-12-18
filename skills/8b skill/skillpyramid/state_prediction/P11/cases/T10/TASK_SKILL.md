# Predict Board State After G3 Click

## Purpose
Predicts the board state after clicking a g3 glyph cell with a known pre-click value of 1, following glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell (A) has glyph g3 and pre-click value 1
2. Apply g3's transition rule for value 1: flip clicked cell and its down-right neighbor
3. Calculate new board state using original values for simultaneous updates

## Retrieved Lessons
- For g3 with pre-click value 1: flip clicked cell (A) and its down-right neighbor (E)
- Use original board state for all calculations
- Apply changes simultaneously to maintain consistency

## Execution Checklist
- Verify clicked cell A has glyph g3 and value 1
- Identify down-right neighbor of A (cell E)
- Flip clicked cell A (1 → 0)
- Flip neighbor E (0 → 1)
- Maintain all other cells unchanged
- Confirm final board state matches transition rules

## Cautions
- Assumes rule tables are available for g3
- Requires original board state for accurate prediction
- Boundary conditions are automatically handled by the rules