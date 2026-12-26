# Predict Board State After Clicking Glyph g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for instance P03 when clicking a g2 cell with known pre-click value

## Possible Strategies
Apply glyph-specific transition rules using original board state, with special handling for g2 cells which only affect themselves

## Retrieved Lessons
- From state-prediction-p03-h15: g2 cells flip only themselves regardless of value (0→1 or 1→0)
- From state-prediction-p03-h04: g2 cells always flip only themselves (confirmed by multiple trajectories)
- From state-prediction-p03-h05: g2 cells on 0 only flip themselves (confirms h15/h04 pattern)

## Execution Checklist
1. Confirm clicked cell is F (row 2, column 3) with glyph g2
2. Verify pre-click value is 0 (as given in initial observation)
3. Apply g2 rule: flip only the clicked cell (F) from 0→1
4. Leave all other cells unchanged
5. Generate new board state using original values for all cells

## Cautions
- Do not apply neighbor changes for g2 cells (confirmed by multiple skill sources)
- Always use original board state for simultaneous updates
- Boundary clipping is not needed for this case (F is within grid)

Current observations and environment feedback always override this skill.