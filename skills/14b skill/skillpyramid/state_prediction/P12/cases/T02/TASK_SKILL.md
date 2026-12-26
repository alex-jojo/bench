# Predict Board State for P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific button (glyph g1) with a known pre-click value (1) using glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and pre-click value (1)
2. Apply the universal cell-value-flip operation to toggle the clicked cell
3. Apply glyph-specific neighbor rules based on the original pre-click state
4. Clip changes at board boundaries and apply all updates simultaneously

## Retrieved Lessons
- **cell-value-flip**: Provides atomic toggle operation for the clicked cell (0↔1)
- **state-prediction-p12-h09**: Confirms that clicking g1 on 1 flips the clicked cell and its right neighbor
- **state-prediction-p12-h06**: Validates that g1 on 1 triggers neighbor flip to the right

## Execution Checklist
1. Confirm the clicked cell is B (row 1, column 2) with value 1
2. Apply [reuse skill: cell-value-flip] to toggle B from 1→0
3. Identify right neighbor C (row 1, column 3) with original value 0
4. Flip right neighbor C from 0→1 using original board state
5. Leave all other cells unchanged (A, D, E, F, G, H, I remain as in original)
6. Combine results to produce final board state

## Cautions
- Only the clicked cell (B) and its right neighbor (C) are affected
- Changes are applied simultaneously using the original board state
- No chained clicks or recursive operations are triggered
- Edge cells (like C in this case) are clipped at board boundaries if needed

Current observations and environment feedback always override this skill.