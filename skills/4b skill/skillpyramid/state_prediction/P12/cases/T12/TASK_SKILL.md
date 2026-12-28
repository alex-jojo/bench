# Predict Board After Clicking g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply glyph-specific transition rules for g2 when clicked cell value is 0, updating the board state according to the rules.

## Possible Strategies
1. Identify the clicked cell (E) and confirm its glyph (g2) and value (0).
2. Apply the transition rules for g2 when clicked is 0: flip the clicked cell, and adjust down and right neighbors based on neighbor_table_00_01_10_11.
3. Update the board state using the original values, ignoring boundary conditions.

## Retrieved Lessons
- **cell-flip-base**: Flip the clicked cell (0 → 1).
- **state-prediction-p12-h08**: Apply neighbor rules for g2: (clicked=0, neighbor=1) → 0.
- **state-prediction-p12-h11**: Flip clicked cell and adjust neighbors based on glyph-specific rules.

## Execution Checklist
1. Confirm clicked cell is E (row 2, column 2) with glyph g2 and original value 0.
2. Flip E from 0 → 1.
3. Apply neighbor_table_00_01_10_11 for g2:
   - Down neighbor (H) was 1 → 0.
   - Right neighbor (F) was 1 → 0.
4. Preserve other cells unchanged.
5. Apply all changes simultaneously using original board state.

## Cautions
- Ensure stencil boundaries are respected (only down and right neighbors are affected).
- Avoid chained clicks.
- Verify neighbor_table_00_01_10_11 is correctly applied for g2 and clicked value 0.
- Current observations and environment feedback always override this skill.