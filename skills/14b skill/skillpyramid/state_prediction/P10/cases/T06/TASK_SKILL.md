# Predict Board State for P10 g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell (button I) with original value 1 in the 3x3 grid for instance P10.

## Possible Strategies
Apply glyph-specific transition rules for g3: toggle the clicked cell and modify neighbors based on original values and neighbor_table_00_01_10_11. Use the toggle-clicked-cell-value skill for base cell flipping and apply neighbor modifications as per retrieved rules.

## Retrieved Lessons
- **toggle-clicked-cell-value**: Core operation to flip the clicked cell's value (0 ↔ 1) without affecting neighbors.
- **state-prediction-p10-h12**: Glyph-specific state transition logic with neighbor tables, including flipping the left neighbor for g3 regardless of original value.

## Execution Checklist
1. **Identify clicked cell**: Button I (row 3, column 3) with glyph g3 and original value 1.
2. **Toggle clicked cell**: Use toggle-clicked-cell-value to flip I from 1 → 0.
3. **Apply g3 neighbor rules**: 
   - According to state-prediction-p10-h12, always flip the left neighbor (cell H) regardless of original value.
   - Cell H (original value 1) is flipped to 0.
4. **Update board state**: 
   - Original board: 000011011 (A-I)
   - After toggle: I becomes 0, H becomes 0.
   - Final board: 000011000 (A-I).

## Cautions
- Assumes neighbor_table data aligns with state-prediction-p10-h12's rule for g3 (always flip left neighbor).
- No explicit neighbor_table provided in context; relies on retrieved skill logic.
- If neighbor_table specifies different behavior for g3 when original value is 1, this prediction may be incorrect.

Current observations and environment feedback always override this skill.