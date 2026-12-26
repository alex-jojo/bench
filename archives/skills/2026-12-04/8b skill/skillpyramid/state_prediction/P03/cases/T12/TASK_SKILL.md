# Predict Board State After g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with a pre-click value of 1, following glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell's pre-click value (1) and glyph (g2)
2. Apply the g2 glyph transition rule for value 1 (unresolved but inferred as self-toggle)
3. Calculate the new board state by toggling the clicked cell

## Retrieved Lessons
- **toggle-cell-value**: Flips the clicked cell's value (0 ↔ 1) without affecting neighbors
- **state-prediction-p03-h20**: For g2 cells, value 0 toggles only the cell; value 1 rule is unresolved but inferred as self-toggle
- **state-prediction-p03-h14**: Glyph-specific neighbor toggles are applied for g1/g3 but not explicitly defined for g2 value 1

## Execution Checklist
1. **Verify pre-click value**: Confirm the clicked cell (C) has value 1
2. **Apply self-toggle**: Toggle the clicked cell's value using `toggle-cell-value` (1 → 0)
3. **Preserve other cells**: Ensure all other cells remain unchanged
4. **Generate final state**: Combine the updated cell with the original board state

## Cautions
- **Unresolved rule**: The g2 value 1 transition rule is not explicitly defined in the provided data
- **No neighbor effects**: Only the clicked cell is modified
- **State preservation**: All changes are based on the original board state before the click

Current observations and environment feedback always override this skill.