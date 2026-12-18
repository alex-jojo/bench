# Predict Board State for P04 Benchmark

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g2 cell with value 1 in the P04 benchmark using transition rules and simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (1)
2. Apply g2 transition rules using the original board state
3. Calculate new state with simultaneous cell updates

## Retrieved Lessons
- **g2 Transition Rule**: Clicking a g2 cell flips the cell and its right neighbor (if exists) using the original board state.
- **Simultaneous Updates**: All changes are applied using the original board state before the click.
- **Boundary Clipping**: Right neighbor is only flipped if it exists (column < 3).

## Execution Checklist
1. **Identify Glyph**: Confirm button B has glyph g2 (row 1, column 2)
2. **Check Value**: Verify clicked cell value is 1
3. **Apply Rule**:
   - Flip clicked cell (B) from 1 → 0
   - Flip right neighbor (C) from 1 → 0
4. **Preserve Other Cells**: Keep A, D, E, F, G, H, I unchanged
5. **Verify**: Ensure changes are applied simultaneously using original state

## Cautions
- Assumes g2 rule applies to all instances (flips cell and right neighbor)
- Requires original board state for accurate prediction
- No evidence of additional neighbor interactions for g2
- Boundary clipping prevents flipping non-existent neighbors

Current observations and environment feedback always override this skill.