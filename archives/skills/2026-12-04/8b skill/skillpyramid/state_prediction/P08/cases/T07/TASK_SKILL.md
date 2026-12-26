# Predict Board State for P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g2 cell with value 1 using transition rules that toggle the cell and adjacent cells based on the original value.

## Possible Strategies
1. Confirm the clicked cell (D) has value 1
2. Toggle the clicked cell's value (0 ↔ 1)
3. Toggle adjacent cells (up, down, left, right) if original value was 1
4. Apply changes simultaneously using the original board state

## Retrieved Lessons
- Use the base toggle operation for value inversion
- Apply glyph-specific rules for g2: toggle adjacent cells when original value is 1
- Maintain original board state for simultaneous updates
- Clip at board boundaries (no action for out-of-bounds cells)

## Execution Checklist
- Verify clicked cell D has value 1 (original state: 011110111)
- Toggle cell D: 1 → 0
- Toggle adjacent cells:
  - Up: A (0 → 1)
  - Right: E (1 → 0)
  - Down: G (1 → 0)
- Leave other cells unchanged (B=1, C=1, F=0, H=1, I=1)
- Confirm final state: 111000011

## Cautions
- Transition rules depend on both glyph type and cell value before click
- Ensure all changes are applied simultaneously using the original board state
- Clip at board boundaries (no wrap-around)
- Do not trigger chained clicks

Current observations and environment feedback always override this skill.