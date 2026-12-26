# Glyph State Conditional Toggle for Instance P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a single click on a glyph (g1, g2, or g3) with value-dependent neighbor transitions, using the original board state for simultaneous updates.

## Possible Strategies
Apply glyph-specific toggle rules based on pre-click cell value (0/1) using the shared `glyph-state-conditional-toggle` logic. For g3, clicking a 1 toggles the cell and its right neighbor (if in bounds).

## Retrieved Lessons
- **glyph-state-conditional-toggle**: Apply glyph-specific neighbor toggles based on pre-click cell value (0/1). For g3, if the original value was 1, toggle the cell to the right (if in bounds).
- **state-prediction-p02-h19**: Observed that clicking g3 on value 1 toggles the cell and its right neighbor (e.g., clicking B toggles B and C).

## Execution Checklist
1. **Identify clicked cell**: Button B (row 1, column 2) with glyph g3.
2. **Check pre-click value**: The clicked cell (B) has value 1.
3. **Toggle clicked cell**: Change B from 1 → 0.
4. **Apply glyph-specific neighbor effects**:
   - For g3 with original value 1: Toggle the cell to the right (C) from 0 → 1.
   - Clip at board boundaries (no out-of-bounds toggles).
5. **Apply all changes simultaneously** using the original board state:
   - Original board: 010111010 (A=0, B=1, C=0, D=1, E=1, F=1, G=0, H=1, I=0).
   - After toggle: B=0, C=1; all other cells remain unchanged.

## Cautions
- Rules for g3 when clicked on 0 are untested (e.g., no right neighbor for column 3).
- Ensure no chained clicks or intermediate state updates are applied.
- Always use the original board state for simultaneous updates.

Current observations and environment feedback always override this skill.