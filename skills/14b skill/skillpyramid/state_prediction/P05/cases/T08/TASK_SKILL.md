# Predicting g3 Click Effects on 3x3 Grids

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for g3 glyphs in 3x3 grid puzzles, specifically when the clicked cell has value 0.

## Possible Strategies
Apply glyph-specific transition rules to determine cell and neighbor updates based on original board state. For g3 cells with value 0, flip the clicked cell and its right neighbor.

## Retrieved Lessons
- **state-prediction-p05-h16**: Confirms that g3 cells clicked on 0 flip themselves and their right neighbor.
- **g2-self-toggle-and-g3-right-flip**: Establishes that g3 affects right neighbor when value is 1, but does not explicitly address 0.
- **state-prediction-p05-h04**: Suggests g3 always flips right neighbor, regardless of value.

## Execution Checklist
1. Confirm the clicked cell is g3 (button E in this case)
2. Verify the original value of the clicked cell is 0
3. Flip the clicked cell (E) from 0 → 1
4. Flip the right neighbor (F) from 1 → 0
5. Leave all other cells unchanged
6. Construct the new board state using original values for simultaneous updates

## Cautions
- This rule applies only to g3 glyphs with value 0
- Right neighbor operations clip at board boundaries (no effect for column 3)
- Does not handle g1 or g2 rules
- No chained click triggers are processed

Current observations and environment feedback always override this skill.