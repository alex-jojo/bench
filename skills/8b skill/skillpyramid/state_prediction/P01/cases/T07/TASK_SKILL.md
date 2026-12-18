# Predict Board State After Clicking g3 Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell with value 1 in a 3x3 grid, applying glyph-specific transition rules using the original board state.

## Possible Strategies
1. Identify the clicked cell (B) and its glyph (g3)
2. Confirm the original value of the clicked cell (1)
3. Apply base toggle operation to the clicked cell
4. Toggle the left neighbor (A) due to g3's rule for original value 1
5. Construct the resulting board state using the original values

## Retrieved Lessons
- **toggle-clicked-cell**: Base operation for flipping cell values (0↔1)
- **state-prediction-p01-h14**: Glyph-specific rules for g3 require toggling left neighbor when original value is 1
- **state-prediction-p01-h10**: g3 transition rules involve self and left neighbor toggles for original value 1

## Execution Checklist
- **Identify clicked cell**: Button B (row 1, column 2) with glyph g3
- **Confirm original value**: Clicked cell value is 1 (from "110000100" board state)
- **Apply base toggle**: Flip clicked cell (B) from 1 to 0
- **Toggle left neighbor**: Flip left neighbor (A) from 1 to 0
- **Preserve other cells**: Keep C, D, E, F, G, H, I unchanged
- **Construct new state**: Resulting state is 000000100

## Cautions
- **Boundary handling**: A is the leftmost column (column 1), so no additional neighbor constraints
- **Original state requirement**: All changes must use the board state before any clicks
- **No chaining**: Changes are applied simultaneously using the original board state

Current observations and environment feedback always override this skill.