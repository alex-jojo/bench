# State Prediction for Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final board state after a single click operation on a specific cell, following glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on its pre-click value (0 or 1). For g2 with value 1, only the clicked cell toggles.

## Retrieved Lessons
- **cell-self-toggle**: Toggle clicked cell's value without affecting neighbors (used when g2 cell is 1)
- **state-prediction-p07-h16**: For g2 cells, value 1 triggers self-toggle only
- **state-prediction-p07-h06**: Glyph-specific rules require checking pre-click value and applying corresponding transitions

## Execution Checklist
1. Parse initial board state "110110010" into cells A-I: [A=1, B=1, C=0, D=1, E=1, F=0, G=0, H=1, I=0]
2. Identify clicked cell A (glyph g2, value 1)
3. Apply rule for g2 with value 1: Toggle only the clicked cell (A) using cell-self-toggle
4. Calculate new board state: A=0, all other cells unchanged
5. Final board state: "010110010"

## Cautions
- Transition rules are based on observed patterns, not explicit definitions
- No chained clicks or neighbor effects for g2 when value is 1
- Changes apply simultaneously to original board state

Current observations and environment feedback always override this skill.