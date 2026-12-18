# Predict Board State for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a glyph-specific button (g2) using transition rules and simultaneous updates based on the original board state.

## Possible Strategies
1. Identify the clicked button's glyph (g2) and original value (1).
2. Retrieve g2 transition rules from state-prediction-p04-h14.
3. Calculate new cell values using neighbor interactions based on the original board state.
4. Apply all changes simultaneously to the original board state.

## Retrieved Lessons
- **g2 Transition Rule**: Clicking a g2 cell flips the cell itself and the cell to its right (if it exists), regardless of its original value.
- **Simultaneous Updates**: All changes are applied using the original board state before the click.
- **Boundary Handling**: If a neighbor does not exist (e.g., rightmost cell), it is skipped.

## Execution Checklist
1. **Identify Glyph and Value**: Confirm the clicked cell (H) has glyph g2 and original value 1.
2. **Apply Rule**: 
   - Flip the clicked cell (H) from 1 → 0.
   - Flip the right neighbor (I) from 0 → 1.
3. **Simultaneous Update**: Ensure all changes use the original board state (before the click).
4. **Boundary Check**: Confirm I is the rightmost cell (no further neighbors).

## Cautions
- Changes must use the original board state, not intermediate updates.
- Neighbor interactions depend on the clicked cell's original value.
- Ensure all cells are processed in A B C D E F G H I order.

Current observations and environment feedback always override this skill.