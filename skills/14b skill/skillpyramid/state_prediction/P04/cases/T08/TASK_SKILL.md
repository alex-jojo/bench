# Predict Board State for Glyph Clicks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for grid-based transition rules with simultaneous updates and boundary clipping.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell's value (0 or 1), update neighboring cells simultaneously using original board state, and clip at boundaries.

## Retrieved Lessons
- **state-prediction-p04-h08** confirms g2 toggles clicked cell and right neighbor regardless of value.
- **state-prediction-p04-h06** validates g2 toggles self and right neighbor for both 0 and 1 values.
- **state-prediction-p04-h13** clarifies g3 toggles self and left neighbor (if exists) for both values.

## Execution Checklist
1. Parse initial board state "101101010" as A-I: [1,0,1,1,0,1,0,1,0]
2. Identify clicked cell B (index 1, value 0) with glyph g2
3. Apply g2 rule: Toggle clicked cell (B) and right neighbor (C)
   - Original B: 0 → 1
   - Original C: 1 → 0
4. Leave other cells unchanged
5. Final board state: [1,1,0,1,0,1,0,1,0] → "110101010"

## Cautions
- Conflicting rules in retrieved skills (e.g., g2 behavior for 0-value cells)
- Assumes no chained clicks or boundary clipping beyond grid
- Requires explicit glyph transition rules not fully provided in context

Current observations and environment feedback always override this skill.