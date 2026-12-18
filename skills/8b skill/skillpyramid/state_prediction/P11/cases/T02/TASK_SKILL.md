# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g3 glyph button with specific neighbor interaction rules, considering the original board state and clicked cell value.

## Possible Strategies
1. Confirm the clicked cell's original value (0/1) and glyph type (g3)
2. Apply glyph-specific transition rules for g3:
   - If clicked value was 0: Flip the clicked cell and its right neighbor
   - If clicked value was 1: Flip the clicked cell and its down-right neighbor
3. Calculate neighbor updates based on clicked value and original neighbor states
4. Generate new board state with simultaneous updates using original values

## Retrieved Lessons
- For g3 with value 0: Flip clicked cell (0→1) and right neighbor (1→0)
- For g3 with value 1: Flip clicked cell (1→0) and down-right neighbor (if exists)
- Use original board state for all calculations
- Clip at board boundaries and keep other cells unchanged

## Execution Checklist
- Verify clicked cell (H) has value 0 and glyph g3
- Identify right neighbor (I) and check its value (1)
- Flip clicked cell (0→1) and right neighbor (1→0)
- Leave all other cells unchanged
- Apply changes simultaneously using original board state

## Cautions
- Glyph rules depend on clicked cell's original value (0/1)
- Neighbor updates use original board state values
- 3x3 board boundaries require clipping
- No chained clicks or intermediate rewards

Current observations and environment feedback always override this skill.