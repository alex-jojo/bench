# Glyph Transition Prediction for g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 1 using state-dependent toggle rules and boundary clipping.

## Possible Strategies
1. Confirm the clicked cell's glyph (g3) and pre-click value (1)
2. Apply g3's rule for value 1: toggle itself and left neighbor
3. Clip at boundaries (no left neighbor for column 1)
4. Apply changes simultaneously using original board state

## Retrieved Lessons
- Use state-dependent toggling for g3: value 1 triggers self and left neighbor toggles
- Clip at boundaries: ignore non-existent neighbors (no left for column 1)
- Apply changes simultaneously using original board state

## Execution Checklist
- Verify clicked cell is g3 (glyph) and value 1 before click
- Check if left neighbor exists (column 1 has no left neighbor)
- Toggle clicked cell (G) from 1 → 0
- Keep all other cells unchanged
- Confirm new state: 101100011

## Cautions
- Ensure simultaneous application of changes using original state
- Verify boundary conditions (no left neighbor for column 1)
- Confirm value check occurs before click
- No diagonal interactions; only left neighbor affected

Current observations and environment feedback always override this skill.