# Skill: Predict Board State After G1 Click

## Purpose
Predict the board state after clicking a cell with glyph g1 when the clicked cell's value is 0, following glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell (A) has glyph g1 and value 0
2. Apply base toggle to cell A using toggle-cell
3. For g1 with value 0, toggle the cell to the left (non-existent, so no change)
4. Apply simultaneous updates using the original board state

## Retrieved Lessons
- Use toggle-cell for base value inversion
- For g1 with value 0, toggle left neighbor (if exists)
- Clip at board boundaries when modifying neighbors

## Execution Checklist
- Verify cell A has glyph g1 and value 0
- Toggle cell A's value (0 → 1)
- Check if left neighbor (non-existent) requires toggle
- Apply changes using original board state "000110101"
- Output new state with only cell A modified

## Cautions
- Ensure all updates use the original board state
- Ignore out-of-bound neighbor toggles
- No cascading effects from this single click