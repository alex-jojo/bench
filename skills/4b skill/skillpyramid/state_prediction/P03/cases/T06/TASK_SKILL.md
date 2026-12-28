# Predict Glyph Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph with specific value and neighbor rules.

## Possible Strategies
1. Identify the clicked cell and its glyph.
2. Apply glyph-specific transition rules to the clicked cell and its neighbors.
3. Use the original board state to calculate neighbor updates.

## Retrieved Lessons
- **cell-value-flip**: Flips the clicked cell's value (0 ↔ 1) independently of its glyph or neighbors.
- **state-prediction-p03-h08**: Handles state transitions for glyphs g1 and g3 with conditional neighbor effects.

## Execution Checklist
1. **Identify the clicked cell**: Confirm the cell is H (row 3, column 2) with glyph g1.
2. **Check the clicked cell's value**: Original value is 1.
3. **Apply glyph-specific rules for g1**:
   - Flip the clicked cell's value from 1 → 0.
   - Update neighbors based on original board state:
     - Left neighbor (G) was 1 → set to 0.
     - Right neighbor (I) was 0 → set to 1.
4. **Update the board state**:
   - A=1, B=1, C=0, D=0, E=1, F=0, G=0, H=0, I=1.
   - Final board state: 110010001.

## Cautions
- Ensure neighbor stencil boundaries are respected (e.g., clip at board edges).
- Use original board values for calculations, not updated ones.
- Verify that neighbor updates follow glyph-specific rules (e.g., g1 toggles left/right neighbors when value is 1).
- No chained clicks or unintended modifications to non-adjacent cells.

Current observations and environment feedback always override this skill.