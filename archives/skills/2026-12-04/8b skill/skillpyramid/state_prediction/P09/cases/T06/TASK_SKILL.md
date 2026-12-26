# Glyph-Specific Toggle Prediction for g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph button with value 0 in a 3x3 grid using state-dependent adjacency rules and boundary handling.

## Possible Strategies
1. Verify the clicked cell (C) is g2 with value 0
2. Apply g2 transition rules: toggle itself and left neighbor (B)
3. Preserve all other cells unchanged
4. Confirm boundary handling for edge cells

## Retrieved Lessons
- Apply unified glyph-specific toggle rules with state-based adjacency logic and boundary handling
- Differentiate between 0/1 cell values for same glyph
- Maintain simultaneous state application using original board values
- Clip boundary interactions (e.g., no left neighbor for column 1)

## Execution Checklist
- Confirm clicked cell (C) is g2 with value 0
- Toggle cell C (0 → 1) and left neighbor B (0 → 1)
- Keep all other cells (A, D, E, F, G, H, I) unchanged
- Verify boundary handling (no additional neighbors to toggle)
- Output updated board state: 011101010

## Cautions
- Ensure rules differentiate between 0/1 cell values for same glyph
- Maintain simultaneous state application using original board values
- Correctly handle boundary clipping for edge cells
- Do not apply cascading effects from chained clicks

Current observations and environment feedback always override this skill.