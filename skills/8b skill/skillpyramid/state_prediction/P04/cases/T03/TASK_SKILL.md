# Glyph Transition Prediction for g2 Click (P04)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g2 glyph cell with a known pre-click value of 0, following state-dependent neighbor toggling rules.

## Possible Strategies
1. Confirm the clicked cell's glyph (g2) and pre-click value (0)
2. Identify left neighbor (column-1) within 3x3 grid boundaries
3. Apply g2 transition rule for value=0: toggle cell and left neighbor
4. Calculate new board state with simultaneous cell updates

## Retrieved Lessons
- **state-prediction-p04-glyph-transition**: Apply g2 rules where value=0 toggles cell and left neighbor, with boundary clipping. Validate neighbor direction is strictly left for value=0.

## Execution Checklist
- Verify clicked cell is g2 (button H, row 3, column 2)
- Confirm pre-click value is 0 (current state: H=0)
- Identify left neighbor: cell G (row 3, column 1)
- Apply toggle to cell H and neighbor G using original state values
- Maintain other cells unchanged (A=0, B=1, C=0, D=0, E=0, F=1, I=0)
- Output new state: 010001110

## Cautions
- Ensure no chained clicks occur - only the clicked cell's rule is applied
- Clip at boundaries: cell G is valid (column 1)
- All changes must use original board state (before click)
- Neighbor direction is strictly left for g2 value=0

Current observations and environment feedback always override this skill.