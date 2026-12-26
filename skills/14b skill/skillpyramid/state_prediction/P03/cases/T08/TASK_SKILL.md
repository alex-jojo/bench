# Predict Board State for Instance P03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a single click on a specific cell in Instance P03, applying glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on original values. For g2, flip only the clicked cell regardless of its value. Clip changes at board boundaries and apply all changes simultaneously using the original board state.

## Retrieved Lessons
- **state-prediction-p03-h15**: Confirmed that g2 flips only the clicked cell (no neighbor changes) when clicked, regardless of its original value (0 or 1).
- **state-prediction-p03-h04**: Reinforces that g2 flips only the clicked cell, with no neighbor effects observed in multiple examples.
- **state-prediction-p03-h05**: Contains conflicting claims about g2 affecting neighbors when clicked on 1, but these are contradicted by consistent evidence in h15 and h04.

## Execution Checklist
1. Identify the clicked cell (F) and its glyph (g2).
2. Confirm the clicked cell's original value (1).
3. Apply the g2 rule: Flip the clicked cell (F) from 1 to 0.
4. Leave all other cells unchanged.
5. Construct the new board state using the original values for all cells except the clicked cell.

## Cautions
- Conflicting rules for g2 in some retrieved skills are disregarded in favor of consistent evidence from h15 and h04.
- No neighbor changes are applied for g2 clicks, even if some skills suggest otherwise.
- Ensure the final board state is constructed using the original values for all cells before the click.

Current observations and environment feedback always override this skill.