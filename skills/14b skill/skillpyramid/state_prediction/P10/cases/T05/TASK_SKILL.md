# Predict Board State for Instance P10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific glyph (g1, g2, or g3) in a 3x3 grid, applying glyph-specific rules and ensuring simultaneous updates using original values.

## Possible Strategies
1. Identify the clicked cell's glyph and original value from the pre-click board state.
2. Toggle the clicked cell's value (0 ↔ 1) using the shared atomic operation.
3. Apply glyph-specific neighbor interaction rules based on the original value:
   - **g1**: If original value is 0, flip the right neighbor (if within bounds).
   - **g2**: If original value is 0, flip the left neighbor (if within bounds).
   - **g3**: Always flip the left neighbor (if within bounds), regardless of original value.
4. Apply all changes simultaneously using the original board state to avoid chained effects.
5. Clip changes at board boundaries (e.g., no left neighbor for column 1).

## Retrieved Lessons
- **toggle-clicked-cell-value**: Provides the base operation to toggle the clicked cell's value without affecting neighbors.
- **state-prediction-p10-h12**: Indicates that glyph-specific neighbor rules (e.g., g2 flipping left neighbor on 0) must be implemented.
- **state-prediction-p10-h08**: Clarifies that for g2, flipping the left neighbor is conditional on the original value being 0.

## Execution Checklist
1. **Identify the clicked cell's position and glyph**:
   - Button G is at row 3, column 1 (position 7 in state_order "ABCDEFGHI").
   - Glyph: g2 (from the provided tiles data).
2. **Determine the original value of the clicked cell**:
   - Pre-click board state: "000110011".
   - Position G (7th character) is 0.
3. **Toggle the clicked cell's value**:
   - Original value: 0 → New value: 1.
4. **Apply glyph-specific neighbor rules**:
   - For g2 with original value 0: Flip the left neighbor (if within bounds).
   - Column 1 has no left neighbor → No change to neighbors.
5. **Construct the new board state**:
   - Original: 0 0 0 1 1 0 0 1 1.
   - After toggle: 0 0 0 1 1 0 1 1 1.
   - No neighbor changes due to boundary clipping.

## Cautions
- Ensure that neighbor modifications are based on the original board state, not the updated one.
- Verify that boundary clipping is applied (e.g., no left neighbor for column 1).
- Do not assume neighbor interaction rules for glyphs not explicitly defined in the retrieved skills.

Current observations and environment feedback always override this skill.