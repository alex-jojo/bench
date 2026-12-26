# Predict Glyph Transition for Instance P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for 3x3 board with glyph-specific rules (g1, g2, g3)

## Possible Strategies
Apply glyph-specific transition rules based on pre-click cell value (0/1), calculate simultaneous updates, and clip changes at board boundaries.

## Retrieved Lessons
- **state-prediction-p05-h12**: Confirmed g2 toggles itself only when value is 1 (no neighbor effects)
- **state-prediction-p05-h09**: Confirmed g2 toggles itself regardless of state (0 or 1)
- **state-prediction-p05-h18**: Confirmed g2 toggles itself regardless of state (0 or 1)

## Execution Checklist
1. **Identify glyph** of clicked cell (C = g2)
2. **Check pre-click value** (given as 1)
3. **Apply g2 rule**: Toggle only the clicked cell (C) from 1 → 0
4. **Clip changes**: No neighbor cells affected for g2
5. **Update board** using original state before click

## Cautions
- Only tested for g2 when value is 1 (no data for value 0)
- Assumes no chained reactions or boundary effects for g2
- Rules apply simultaneously using original board state

Current observations and environment feedback always override this skill.