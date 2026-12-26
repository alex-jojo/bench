# Predict Board State for Instance P11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after applying glyph-specific toggle rules to a clicked cell, using original board values for simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph and original value
2. Apply glyph-specific rules using the shared cell-toggle-self operation
3. Update only the clicked cell and any specified neighbors based on original values
4. Clip changes at board boundaries and leave other cells unchanged

## Retrieved Lessons
- **cell-toggle-self**: Core operation to flip the clicked cell's value (0↔1) independently of neighbors
- **state-prediction-p11-h04**: Glyph-specific rules for g1, g2, g3:
  - g3 clicked on 1: Only toggle self (no neighbor changes)
  - g3 clicked on 0: Toggle self and right neighbor (if within bounds)

## Execution Checklist
1. Confirm the clicked cell (I) has glyph g3 and original value 1
2. Use [reuse skill: cell-toggle-self] to flip the clicked cell from 1→0
3. Verify g3 rules for value 1: No neighbor changes required
4. Apply update to original board state 100010011
5. Ensure all other cells remain unchanged (A-H stay as 10001001)
6. Final board state: 100010010

## Cautions
- Must use original board values for all calculations
- Changes apply simultaneously, not sequentially
- Boundary clipping required for out-of-bounds neighbors
- Do not assume rules for untested cases (e.g., g3 on 0)

Current observations and environment feedback always override this skill.