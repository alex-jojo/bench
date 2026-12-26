# Predict Board State for P08 Benchmark

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g1 and value 0 in the P08 benchmark, following the transition rules for glyph-specific behavior.

## Possible Strategies
1. Confirm the clicked cell (B) has glyph g1 and value 0
2. Apply the g1 transition rule for 0 value: toggle the clicked cell itself
3. Maintain all other cells unchanged
4. Output the new board state with the updated value

## Retrieved Lessons
- Use the base toggle operation for value inversion (toggle-cell-value)
- For g1 glyph: when value is 0, only toggle the clicked cell
- When value is 1, toggle adjacent cells (up/down/left/right)
- Apply changes simultaneously using the original board state
- Clip at board boundaries and avoid chained clicks

## Execution Checklist
- Verify clicked cell B has glyph g1 and value 0
- Toggle cell B's value from 0 to 1
- Keep all other cells unchanged (A=0, C=1, D=1, E=0, F=0, G=0, H=0, I=0)
- Construct new board state: 0 1 1 1 0 0 0 0 0

## Cautions
- Ensure no neighboring cells are modified when original value is 0
- Maintain simultaneous updates using the original board state
- Clip at boundaries (no action for out-of-bounds cells)
- Do not trigger chained clicks

Current observations and environment feedback always override this skill.