# Predict Board State After g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g2 glyph cell with value 0 using value-dependent neighbor interaction rules on a 3x3 grid.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and original value (0)
2. Apply g2's value-dependent rules: flip itself and left neighbor
3. Calculate new state using original board values
4. Maintain simultaneous updates and boundary clipping

## Retrieved Lessons
- Use value-dependent neighbor interaction rules from board-transition-rules-g1g2g3
- Apply changes based on original board state
- Flip clicked cell (0→1) and left neighbor (0→1)
- Keep other cells unchanged

## Execution Checklist
- Confirm clicked cell E has glyph g2 and value 0
- Identify left neighbor D (row 2, column 1)
- Flip clicked cell E from 0 to 1
- Flip left neighbor D from 0 to 1
- Maintain all other cells (A=0, B=1, C=0, F=0, G=0, H=1, I=1)
- Output new state: 0 1 0 1 1 0 0 1 1

## Cautions
- Ensure rules apply to original board state
- Verify left neighbor exists (D is valid)
- No chaining or sequential updates
- Boundary cells (like C, F, G, I) have limited neighbors

Current observations and environment feedback always override this skill.