# Predict Next State for Instance P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for glyph-based board transitions in Instance P05

## Possible Strategies
Apply glyph-specific transition rules based on the clicked cell's value (0 or 1). Use original board state for simultaneous updates and clip at boundaries.

## Retrieved Lessons
- **state-prediction-p05-h12** provides detailed rules for g3 cells: when 0, toggle only self; when 1, toggle self and right neighbor.
- **state-prediction-p05-h09** confirms g3 toggles self and right neighbor when 1, but this skill prioritizes h12's value-dependent rules.

## Execution Checklist
1. **Verify clicked cell**: Confirm it's E (row 2, column 2) with glyph g3 and value 0.
2. **Apply g3 rule for 0**: Toggle only the clicked cell (E) from 0 → 1.
3. **Clip at boundaries**: No right neighbor for E (column 2), so only E changes.
4. **Update board state**: Use original values for all toggles (no chained clicks).

## Cautions
- Rules are glyph-specific and depend on the clicked cell's value (0 or 1).
- Changes are applied simultaneously using original values, not updated ones.
- No chained clicks are processed.

Current observations and environment feedback always override this skill.