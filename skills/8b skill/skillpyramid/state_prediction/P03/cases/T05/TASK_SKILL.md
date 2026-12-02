# Predict Board State for P03 (g1 Cell Click)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 1 in the 3x3 grid, following glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell (B) has glyph g1 and value 1
2. Apply g1 transition rules for 1-value cell: toggle itself, right neighbor, and cell below
3. Calculate new board state using original values for simultaneous updates

## Retrieved Lessons
- **toggle-cell-value**: Flips clicked cell's value (0 ↔ 1)
- **state-prediction-p03-h20**: g1 cells with value 1 toggle themselves, right neighbor, and cell below
- **state-prediction-p03-h14**: Glyph-specific rules require explicit neighbor toggles beyond base value flip

## Execution Checklist
1. **Verify clicked cell**: Confirm B (row 1, column 2) has glyph g1 and value 1
2. **Apply base toggle**: Use `toggle-cell-value` to flip B from 1 → 0
3. **Toggle right neighbor**: Flip C (row 1, column 3) from 1 → 0
4. **Toggle cell below**: Flip E (row 2, column 2) from 0 → 1
5. **Preserve other cells**: Keep A, D, F, G, H, I unchanged
6. **Simultaneous update**: Apply all changes based on original board state (111101110)

## Cautions
- **Boundary handling**: Valid only for non-edge cells (B is not on edge)
- **State preservation**: All calculations use pre-click values
- **Neighbor specificity**: g1 value=1 requires explicit right/below toggles beyond base flip
- **No chaining**: Only B, C, and E are modified

Current observations and environment feedback always override this skill.