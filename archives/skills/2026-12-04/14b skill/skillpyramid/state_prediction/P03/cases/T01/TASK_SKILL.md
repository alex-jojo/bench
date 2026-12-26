# Predict Glyph Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for glyph-based puzzles with value-dependent neighbor toggling rules

## Possible Strategies
Apply glyph-specific transition rules based on clicked cell's value, toggling adjacent cells while preserving original board state for simultaneous updates

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: Confirmed that g1 toggles itself and right/down neighbors when value is 1
- **state-prediction-p03-h08**: Observed that clicking B (g1) when value is 1 toggles B, C, and E
- **value-dependent-neighbor-toggle-schema**: General pattern where g1 toggles right/down on 1, g2 toggles left/up on 1, and g3 toggles itself regardless

## Execution Checklist
1. **Identify clicked cell** (B) and its **pre-click value** (1)
2. **Apply g1 rule**: Toggle clicked cell (B) and its right (C) and down (E) neighbors
3. **Clip changes at board boundaries**: All affected cells (B, C, E) are within bounds
4. **Apply all changes simultaneously** using original board state (110011000)

## Cautions
- Requires explicit glyph transition rules not provided in context
- Assumes standard neighbor toggling without confirmation
- Boundary clipping rules need explicit validation

Current observations and environment feedback always override this skill.