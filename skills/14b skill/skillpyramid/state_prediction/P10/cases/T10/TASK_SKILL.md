# Predict Glyph Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for cellular automata with glyph-specific transition rules. Predicts the board state after a single click based on the clicked glyph and its value.

## Possible Strategies
Apply glyph-specific transition rules based on clicked cell value, using original board state for simultaneous updates.

## Retrieved Lessons
- **toggle-cell-value**: Provides base mechanism for cell value inversion (0 ↔ 1)
- **state-prediction-p10-h16**: Demonstrates glyph-specific rule application for g1 (toggles self when value is 1)
- **state-prediction-p10-h05**: Shows handling of glyph transition rules with toggle operations (g1 toggles self regardless of value)

## Execution Checklist
1. **Identify the clicked cell's glyph and value** (from initial observation)
   - Clicked cell: B (g1, value 1)
2. **Apply glyph-specific rule**:
   - For **g1** with value **1**: Toggle the cell's value using [reuse skill: toggle-cell-value]
   - No neighboring cells are affected for g1
3. **Clip changes at board boundaries** (not needed here, as only B changes)
4. **Apply all changes simultaneously** using the original board state

## Cautions
- Requires explicit knowledge of glyph-specific rules (g1 toggles self regardless of value)
- Must use original board state for simultaneous updates (no chained clicks)
- Boundary clipping is enforced (no out-of-bounds changes)

Current observations and environment feedback always override this skill.