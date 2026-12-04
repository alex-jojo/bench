# State Prediction for g1 Click on Value 1 in Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell (B) with value 1 in instance P12, applying glyph-specific transition rules

## Possible Strategies
Apply the g1 transition rule for value 1: toggle the clicked cell and the cell below (row+1, same column), using the cell-toggle operation for value inversion

## Retrieved Lessons
- cell-toggle: Fundamental operation for inverting cell values (0 ↔ 1)
- state-prediction-p12-h11: Glyph-specific rule for g1 - when value is 1, toggle the cell below

## Execution Checklist
1. Confirm clicked cell (B) has value 1
2. Toggle clicked cell B using [reuse skill: cell-toggle]
3. Identify the cell below B (E at row 2, column 2)
4. Toggle cell E using [reuse skill: cell-toggle]
5. Apply changes simultaneously using original board state
6. Clip changes at board boundaries (no out-of-bounds modifications)

## Cautions
- Only the clicked cell and its specified neighbor (cell below) should be modified
- Boundary conditions must be respected (no wrap-around)
- Changes must be applied simultaneously using original state
- No chained clicks or additional neighbor modifications should be triggered

Current observations and environment feedback always override this skill.