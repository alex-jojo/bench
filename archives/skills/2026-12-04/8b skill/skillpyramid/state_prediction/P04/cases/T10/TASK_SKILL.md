# Glyph Transition Prediction for g2 Click (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with value 1, applying state-dependent neighbor toggling and boundary clipping rules.

## Possible Strategies
1. Confirm the clicked cell's glyph (g2) and value (1) from the observation
2. Apply g2's value-1 rule: toggle the cell itself and the cell to the right (if within bounds)
3. Clip at boundaries for edge cells
4. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **state-prediction-p04-glyph-transition** provides the core transition rules:
  - g2 value 1: toggle cell and right neighbor (with boundary clipping)
  - Changes must use original board state for simultaneous updates

## Execution Checklist
- Verify clicked cell is g2 with value 1 (F in this case)
- Check right neighbor existence (column 3 has no right neighbor)
- Toggle clicked cell (F) from 1 → 0
- Leave other cells unchanged
- Confirm all updates use the original board state (101011001)

## Cautions
- Boundary cells (like F in column 3) only affect valid neighbors or themselves
- Always use the original board state for all calculations
- No chained clicks - only the clicked cell's rule is applied

Current observations and environment feedback always override this skill.