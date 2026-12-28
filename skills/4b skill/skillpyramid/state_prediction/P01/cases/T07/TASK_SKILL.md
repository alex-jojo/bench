# Predict G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with original value 1, applying flip and neighbor rules.

## Possible Strategies
1. Identify the clicked cell (B) and its glyph (g3).
2. Flip the clicked cell from 1 → 0.
3. Apply neighbor modifications based on g3's stencil (up and left neighbors) using the original board state.

## Retrieved Lessons
- **flip-cell**: Handles cell flipping and neighbor modifications based on glyph and cell state.
- **neighbor_table_00_01_10_11**: Determines neighbor updates based on (clicked, neighbor) combinations.

## Execution Checklist
1. **Confirm clicked cell**: Button B (row 1, column 2) with glyph g3.
2. **Flip clicked cell**: Original value 1 → new value 0.
3. **Apply neighbor modifications**:
   - **Up neighbor**: Invalid (row 0, column 2) → ignored.
   - **Left neighbor (A)**: Original value 1. Use neighbor_table_00_01_10_11 for (clicked=1, neighbor=1) → new value 0.
4. **Update board**: Apply all changes simultaneously using the original state.

## Cautions
- Stencil definitions for g3 are implicit; assume standard neighbor patterns unless specified.
- Clip at board boundaries; ignore cells outside the board.
- Do not chain clicks; apply all changes simultaneously.

Current observations and environment feedback always override this skill.