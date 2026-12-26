# Predict Next Board State for Instance P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for 3x3 board with glyphs g1/g2/g3 following specific rules

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors using original board values, with simultaneous updates

## Retrieved Lessons
- state-prediction-p06-h03: Provides glyph-specific transition rules for g1/g2/g3
- state-prediction-p06-h06: Contains state transition rules for P06 glyphs
- state-prediction-p06-h01: Confirms g2 always flips self and left neighbor regardless of value

## Execution Checklist
1. Identify clicked cell (C) and its glyph (g2) and value (1)
2. Apply rule for g2 with value 1: Flip self and left neighbor
3. Use original board values (011111100) for calculations
4. Clip at board boundaries (no up neighbor for row 1)
5. Update all cells simultaneously:
   - Clicked cell (C) flips from 1 → 0
   - Left neighbor (B) flips from 1 → 0
   - All other cells remain unchanged

## Cautions
- Must use original board values for all calculations
- Ensure simultaneous updates (no chained clicks)
- Respect boundary clipping (no up neighbor for row 1)
- Rule for g2 when value=1 is inferred from multiple trajectories but not explicitly tested in all cases

Current observations and environment feedback always override this skill.