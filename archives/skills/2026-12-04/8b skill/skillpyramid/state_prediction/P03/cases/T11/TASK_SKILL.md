# Predict Board State After G1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 1 using glyph-specific transition rules.

## Possible Strategies
1. Verify the clicked cell (H) is g1 with value 1
2. Apply g1 transition rules for value 1: toggle self, right neighbor, and below neighbor (if within bounds)
3. Compute new board state using original values for all cells

## Retrieved Lessons
- **toggle-cell-value**: Toggles a cell's value (0 ↔ 1) without affecting neighboring cells
- **state-prediction-p03-h14**: Applies glyph-specific toggle rules using atomic cell-value toggle
- **state-prediction-p03-h20**: Defines g1 rules: value 1 → toggle self, right, and below neighbors

## Execution Checklist
1. **Verify Clicked Cell**: Confirm H is g1 with value 1 (from initial observation)
2. **Apply Transition Rules**:
   - Toggle H (self) from 1 → 0
   - Toggle I (right neighbor) from 1 → 0
   - No cell below H (boundary condition)
3. **Compute New State**:
   - Keep all cells unchanged except H and I
   - Final state: 111010100

## Cautions
- Assumes correct identification of neighbors (no cell below H)
- Requires exact value before click (confirmed as 1)
- No chained clicks or additional effects