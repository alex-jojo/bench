# Predict Board State for Instance P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in instance P08, applying glyph-specific transition rules based on the clicked cell's original value.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors using original board values, considering the clicked cell's initial value (0 or 1). For g1, flipping the cell's value and potentially affecting neighbors based on its original value.

## Retrieved Lessons
- **state-prediction-p08-h12**: When clicking a g1 cell, if the cell is 0, flip self only. If 1, flip self and down-left neighbor.
- **state-prediction-p08-h11**: g1 toggles only if original value is 0 (untested for 1). g3 toggles always.
- **state-prediction-p08-h01**: g1 always flips self only, regardless of value. g2 flips self if 1, self+left if 0.
- **state-prediction-p08-h14**: All glyphs flip self only, no neighbor effects observed.
- **state-prediction-p08-h17**: g1 flips self and column below if 0. g2 flips self only. g3 flips self if 0.

## Execution Checklist
1. **Identify clicked cell**: Button B (row 1, column 2) with glyph g1.
2. **Check original value**: The clicked cell value is 0 (from initial observation).
3. **Apply glyph rule for g1 when value is 0**: Flip the clicked cell (B) only. No neighbor changes.
4. **Update board state**: Flip B from 0 to 1. All other cells remain unchanged.
5. **Generate new board state**: Original state "000111010" becomes "010111010".

## Cautions
- Must use original board values for all calculations (no sequential updates).
- Neighbor effects depend on both clicked value and neighbor's original value.
- Conflicting rules exist across retrieved skills; prioritize rules with explicit value-based conditions (e.g., h12's g1 rules).
- Boundary clipping applies for edge cells (e.g., no down-left neighbor for row 1).

Current observations and environment feedback always override this skill.