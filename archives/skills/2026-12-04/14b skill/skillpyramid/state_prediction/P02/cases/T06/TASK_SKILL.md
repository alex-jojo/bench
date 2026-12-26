# Glyph State Conditional Toggle for P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions for instance P02 when clicking a g2 cell with pre-click value 1, using glyph-specific rules that only toggle the clicked cell and leave neighbors unchanged.

## Possible Strategies
Apply the shared glyph-state-conditional-toggle logic with the specific knowledge that g2 cells only toggle themselves when clicked, regardless of their pre-click value (0 or 1). No neighbor effects are triggered for g2.

## Retrieved Lessons
- **glyph-state-conditional-toggle**: Provides the foundational logic for toggling cells and applying neighbor effects based on pre-click value and glyph type.
- **state-prediction-p02-h13**: Confirms g2 cells toggle themselves regardless of value (0→1 or 1→0) with no neighbor effects.
- **state-prediction-p02-h03**: Validates that g2 cells (C, D, E) only toggle themselves when clicked, with no impact on adjacent cells.

## Execution Checklist
1. Confirm the clicked cell (C) has glyph g2 and pre-click value 1
2. Toggle the clicked cell's value from 1 → 0
3. Leave all neighboring cells unchanged (no neighbor effects for g2)
4. Apply the change simultaneously using the original board state
5. Generate the new board state as a string in A B C D E F G H I order

## Cautions
- This skill assumes no neighbor effects for g2 based on observed evidence. If new evidence emerges about g2 affecting neighbors, this rule must be updated.
- Always use the original board state for calculations to avoid chained clicks or incorrect propagation.
- The prediction applies only to a single click operation and does not account for multiple sequential clicks.

Current observations and environment feedback always override this skill.