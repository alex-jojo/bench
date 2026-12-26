# Predict G2 Click Effect on 3x3 Grid

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell on a 3x3 grid, applying the transition rules for g2 glyphs.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and its original value (1)
2. Apply the g2 transition rule: flip the clicked cell and its right neighbor (if within bounds)
3. Use original board state values for all calculations
4. Update cells simultaneously without triggering chained clicks

## Retrieved Lessons
- From state-prediction-p01-h18: g2 cells always flip themselves and their right neighbor when clicked, regardless of value
- From state-prediction-p01-h16: Confirmed that g2 cells with value 1 flip themselves and their right neighbor
- From state-prediction-p01-h06: Board state updates use original values for all calculations

## Execution Checklist
1. Confirm clicked cell is G (row 3, column 1) with glyph g2 and value 1
2. Identify right neighbor (column 2, cell H)
3. Flip clicked cell G from 1 → 0
4. Flip right neighbor H from original value 0 → 1
5. Leave all other cells unchanged
6. Construct new board state string using original values for unaffected cells

## Cautions
- Only apply to g2 glyphs; other glyphs have different rules
- Always use original values for all calculations
- Do not trigger chained clicks or apply rules to neighboring cells beyond specified stencils
- Boundary clipping applies: no right neighbor for column 3 cells

Current observations and environment feedback always override this skill.