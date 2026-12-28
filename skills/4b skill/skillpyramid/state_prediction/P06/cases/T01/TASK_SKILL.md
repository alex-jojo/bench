# Predict Glyph g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph on a 3x3 grid with specific transition rules.

## Possible Strategies
1. Identify the clicked cell (C) and its value (0).
2. Apply g2 transition rules: flip the cell and update neighbors based on original values.
3. Compute new board state using original values.

## Retrieved Lessons
- **glyph-driven-state-transition-management**: Apply glyph-specific rules for g2.
- **state-prediction-p06-h19**: g2 cells flip and affect all neighbors based on original values.

## Execution Checklist
- **Identify clicked cell**: C (row 1, column 3) with glyph g2 and value 0.
- **Apply g2 rules**: 
  - Flip clicked cell (0 → 1).
  - Update neighbors (B and F) based on original values.
- **Neighbor updates**:
  - B (original 0): (clicked=0, neighbor=0) → 1.
  - F (original 1): (clicked=0, neighbor=1) → 1.
- **New board state**: 011011011.

## Cautions
- Assumes standard neighbor stencil for g2.
- Verify neighbor updates using original values.
- No chained clicks or delayed updates.

Current observations and environment feedback always override this skill.