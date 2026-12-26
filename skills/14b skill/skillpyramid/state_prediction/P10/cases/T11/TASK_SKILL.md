# Predict Board State After g2 Click (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a g2 glyph cell (button E) with value 1 in instance P10, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and original value (1)
2. Apply the base toggle operation to the clicked cell
3. Check if neighbor interactions are required based on the glyph and original value
4. Update the board state using original values and clipping at boundaries

## Retrieved Lessons
- **toggle-clicked-cell-value**: Provides atomic operation to flip clicked cell's value (0 ↔ 1) without modifying neighbors
- **state-prediction-p10-h12**: Defines glyph-specific state transitions, noting g2 only affects left neighbor when clicked value is 0

## Execution Checklist
1. Confirm clicked cell (E) has glyph g2 and original value 1
2. Toggle the clicked cell's value using the shared operation (1 → 0)
3. Verify no neighbor interactions are required for g2 with original value 1
4. Apply changes simultaneously using original board state
5. Clip at board boundaries (no out-of-bounds modifications)
6. Ensure no unintended changes to other cells

## Cautions
- g2's neighbor interaction rules are only defined for original value 0 (flip left neighbor)
- No neighbor effects are specified for g2 when original value is 1
- Always use original board state for calculations to avoid chained effects
- Boundary clipping must be applied to prevent out-of-grid modifications

Current observations and environment feedback always override this skill.