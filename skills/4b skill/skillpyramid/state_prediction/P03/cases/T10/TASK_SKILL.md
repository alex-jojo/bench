# Predict Board After G1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph on cell I (row 3, column 3) with initial state 000011111.

## Possible Strategies
1. Identify glyph g1's transition rules (toggle cell value and affect neighbors).
2. Apply rules for g1 when clicked cell is 1: toggle cell value and set left neighbor to 0.
3. Use original board state for simultaneous updates.

## Retrieved Lessons
- **cell-value-flip**: Toggles clicked cell's value (0 ↔ 1).
- **state-prediction-p03-h08**: For g1, toggle cell value and modify neighbors based on original state.
- **state-prediction-p03-h20**: For g1, if clicked is 1, set left neighbor to 0.

## Execution Checklist
1. Confirm cell I's glyph is g1 and value is 1.
2. Toggle cell I's value from 1 → 0.
3. Set left neighbor (H) from 1 → 0.
4. Apply changes simultaneously using original board state.
5. Verify no other neighbors are affected (no right neighbor).

## Cautions
- Ensure stencil boundaries are respected (no out-of-bounds neighbors).
- Verify neighbor_table application for (clicked=1, neighbor=1) → 0.
- No chained clicks or boundary violations.

Current observations and environment feedback always override this skill.