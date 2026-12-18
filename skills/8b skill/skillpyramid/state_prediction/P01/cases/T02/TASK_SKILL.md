# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1, applying glyph-specific transition rules and neighbor interactions using the original board state.

## Possible Strategies
1. **Identify the clicked cell**: Locate button G (row 3, column 1) with glyph g2.
2. **Confirm original value**: Verify the clicked cell's value is 1 (from board state "110011110").
3. **Apply g2 transition rules**:
   - Toggle the clicked cell (G) from 1 → 0.
   - Toggle the right neighbor (H) from 1 → 0 (since original value was 1).
4. **Simultaneous updates**: Apply changes using the original board state before any modifications.

## Retrieved Lessons
- **Base Toggle**: Use `toggle-clicked-cell` to flip the clicked cell's value (0 ↔ 1).
- **g2 Neighbor Rule**: When g2 is clicked and original value is 1, toggle the right neighbor.
- **Boundary Handling**: Ensure neighbor checks respect board boundaries (e.g., no right neighbor for column 3).

## Execution Checklist
- **Step 1**: Confirm clicked cell is G (row 3, column 1) with glyph g2.
- **Step 2**: Verify original value of G is 1 (from "110011110").
- **Step 3**: Toggle G to 0 using base toggle rule.
- **Step 4**: Toggle right neighbor H (original value 1 → 0).
- **Step 5**: Final board state: 110011000 (A=1, B=1, C=0, D=0, E=1, F=1, G=0, H=0, I=0).

## Cautions
- **No Chaining**: All changes use the original board state ("110011110").
- **Neighbor Rules**: Only apply right neighbor toggle for g2 when original value is 1.
- **Boundary Check**: H is valid (column 2), so no boundary issues.
Current observations and environment feedback always override this skill.