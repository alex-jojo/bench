# Predict Glyph Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for glyph-based puzzles where clicking a cell toggles its value and potentially affects neighbors based on its pre-click value.

## Possible Strategies
Apply glyph-specific transition rules based on clicked cell's value, toggling adjacent cells while preserving original board state for simultaneous updates.

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: General rule for value-dependent neighbor toggling (g1/g2/g3). For g3, toggles itself and right cell if value is 1.
- **state-prediction-p03-h05**: Instance-specific confirmation that g3 toggles itself and right cell when value is 1 (e.g., clicking D toggles E when value is 1).
- **value-dependent-neighbor-toggle-schema**: Emphasizes simultaneous application of rules using original board state.

## Execution Checklist
1. **Identify clicked cell**: Button E (row 2, column 2), glyph g3, value 1.
2. **Toggle self**: Change E (1 → 0).
3. **Check value-dependent neighbor effect**: Since value is 1, toggle right neighbor (F).
4. **Clip at boundaries**: F is within bounds (column 3).
5. **Apply changes simultaneously**: Use original board state (110111100) as baseline.

## Cautions
- Do not assume neighbor effects for untested cases (e.g., g3 on 0).
- Ensure all changes are applied simultaneously using original state.
- Rules apply independently of the goal and remaining clicks.

Current observations and environment feedback always override this skill.