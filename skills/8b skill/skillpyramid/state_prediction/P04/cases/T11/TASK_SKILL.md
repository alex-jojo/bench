# Predict Board State for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after applying glyph-specific transition rules for a 3x3 grid with g1/g2/g3 glyphs.

## Possible Strategies
1. Identify the clicked cell's glyph and value
2. Apply transition rules based on glyph type and clicked value
3. Calculate neighbor updates using original board state
4. Apply all changes simultaneously

## Retrieved Lessons
- For g1 cells: Clicking toggles the cell's value without affecting neighbors
- For g2 cells: Clicking toggles the cell and its right neighbor
- For g3 cells: Clicking toggles the cell and all cells in the same row/column

## Execution Checklist
1. Confirm clicked cell is G (row 3, column 1) with glyph g1
2. Verify initial value is 0 (as per "010011000" state)
3. Apply g1 rule: Toggle clicked cell (0→1) with no neighbor changes
4. Maintain other cells unchanged (B=1, D=0, E=1, F=1, H=0, I=0)
5. Output new state: 010011100

## Cautions
- Ensure all updates use original board state
- Clip boundary accesses (no out-of-bounds neighbors)
- Avoid chained clicks (only apply single click effect)

Current observations and environment feedback always override this skill.