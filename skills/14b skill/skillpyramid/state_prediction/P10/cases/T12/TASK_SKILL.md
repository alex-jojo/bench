# Predict Board State for P10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in Instance P10, applying glyph-specific transition rules and ensuring neighbor interactions are handled correctly.

## Possible Strategies
1. Identify the clicked cell's glyph and original value from the pre-click state
2. Apply the glyph-specific transition rule using the original board state
3. Toggle the clicked cell's value if required by the glyph rule
4. Modify neighbors as specified by the glyph rule (if applicable)
5. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **toggle-clicked-cell-value**: Provides atomic operation to flip a cell's value (0 ↔ 1) without affecting neighbors
- **state-prediction-p10-h05**: Confirms that for g1, clicking toggles only the clicked cell regardless of original value (0 or 1)
- **state-prediction-p10-h12**: Defines glyph-specific neighbor rules (g1 flips right neighbor on 0, g3 flips left neighbor always)

## Execution Checklist
1. **Identify clicked cell**:
   - Button D (row 2, column 1) with glyph g1
   - Pre-click value: 0 (from board "101011110")

2. **Apply glyph-specific rules**:
   - For **g1**: Toggle only the clicked cell (no neighbor effects)
   - From evidence in state-prediction-p10-h05, clicking g1 with value 0 only toggles the cell itself

3. **Update board state**:
   - Toggle D (value 0 → 1)
   - Leave all other cells unchanged
   - Apply changes simultaneously using original board state

4. **Verify outcome**:
   - Confirm only D's value changed
   - Ensure no neighbor modifications occurred
   - Final board state: "101111110"

## Cautions
- Always use original board state for neighbor checks to avoid chained effects
- g1 rules do not involve neighbor interactions regardless of original value
- Ensure no assumptions about unobserved glyph behaviors (e.g., g1 affecting neighbors)

Current observations and environment feedback always override this skill.