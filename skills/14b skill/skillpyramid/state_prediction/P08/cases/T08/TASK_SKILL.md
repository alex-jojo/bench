# Predict Board State After g1 Click on 0-Value Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 grid state after clicking a g1 glyph cell with value 0, applying glyph-specific rules and simultaneous updates.

## Possible Strategies
1. Toggle the clicked cell's value (0 → 1) using the toggle-cell-value operation
2. For g1 cells with pre-click value 0, also toggle the cell directly below (if within bounds)
3. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **toggle-cell-value**: Provides the base operation to invert a cell's value (0 ↔ 1)
- **state-prediction-p08-h18**: Confirms g1 rules: clicking a 0-value g1 cell toggles itself and the cell directly below
- **state-prediction-p08-h06**: Validates that g1's 0-value click affects the cell below (H in this case)

## Execution Checklist
1. Parse the original board state string "100101100" into individual cell values
2. Identify the clicked cell (E at position 5) with value 0 and glyph g1
3. Apply toggle-cell-value to E: 0 → 1
4. Since E was 0, also toggle the cell directly below (H at position 8): 0 → 1
5. Leave all other cells unchanged
6. Reconstruct the new board state string with updated values

## Cautions
- Only the original board state is used for simultaneous updates
- No chained operations or additional neighbor effects beyond explicitly defined rules
- The rule for g1 cells with value 0 is specific to toggling the cell below (H in this case)
- No intermediate rewards are considered - only the final board state matters

Current observations and environment feedback always override this skill.