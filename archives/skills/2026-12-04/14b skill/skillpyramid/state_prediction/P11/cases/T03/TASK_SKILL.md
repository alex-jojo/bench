# Predict Next Board State After Clicking g1 Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3×3 board state after clicking a g1 glyph cell with value 0 on Instance P11 (specifically button F at row 2, column 3).

## Possible Strategies
Apply glyph-specific transition rules for g1 when clicking a 0-value cell, using original board state to determine neighbor updates without chained reactions.

## Retrieved Lessons
- **cell-toggle**: Provides base mechanism for value inversion and neighbor update separation
- **state-prediction-p11-h13**: Confirms that clicking a g1 cell with value 0 toggles the cell and the one directly below (if in bounds)
- **state-prediction-p11-h14**: Shows that g1 rules depend on the cell's value and glyph type

## Execution Checklist
1. **Identify the clicked cell**: Button F (row 2, column 3), glyph g1, value 0
2. **Check the initial board state**: 
   - Original state: `110010010` → A:1, B:1, C:0, D:0, E:1, F:0, G:0, H:1, I:0
3. **Apply g1 transition rule for value 0**:
   - Toggle clicked cell (F) from 0 → 1
   - Toggle cell directly below (I) from 0 → 1 (within bounds)
4. **Clip updates at board boundaries**: No out-of-bounds changes
5. **Do not trigger chained clicks**: Apply changes simultaneously using original state

## Cautions
- Transition rules for g1 may vary based on cell position (e.g., edge vs center)
- Must use original board state for all calculations, not intermediate updates
- No intermediate rewards mean accuracy must be guaranteed in single step

Current observations and environment feedback always override this skill.