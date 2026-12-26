# Predict Next Board State for Instance P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for a 3x3 grid with glyph-based transition rules after clicking a specific cell.

## Possible Strategies
Apply glyph-specific transition rules using original board state values, with special attention to whether the clicked cell was 0 or 1.

## Retrieved Lessons
- From state-prediction-p08-h12: Glyph g3 has value-dependent rules - when 1, flip self and right neighbor; when 0, flip self only.
- From state-prediction-p08-h06: Neighbor effects are possible but require explicit rules.
- From state-prediction-p08-h14: Observed that g3 toggles self regardless of value, but no neighbor effects.

## Execution Checklist
1. Identify clicked cell (H) and its original value (0)
2. Verify glyph (g3) and apply its transition rule:
   - For g3 with value 0: Flip self only
   - No neighbor changes required
3. Update board state using original values for all calculations
4. Clip changes at board boundaries (no effect beyond edges)
5. Ensure all changes are applied simultaneously

## Cautions
- Neighbor effects depend on explicit rules - only apply if documented
- Always use original board state for calculations
- Boundary clipping required for edge cells
- No chained clicks or intermediate rewards

Current observations and environment feedback always override this skill.