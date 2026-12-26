# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts how opening a valve affects four tanks (A, B, C, D) based on comparisons between connected tanks, applying simultaneous adjustments and ensuring non-negative levels.

## Possible Strategies
1. Identify tanks connected to the specified valve (V2 connects B and C)
2. Apply adjustments based on comparison (LOW means B increases by 1, C decreases by 1)
3. Simultaneously update connected tanks
4. Clamp values to zero if necessary

## Retrieved Lessons
- Valve V2's LOW comparison adjustment: B+1, C-1 (from valve-comparison-effects)
- Simultaneous updates for connected tanks
- Zero-bound constraints (no negative levels)

## Execution Checklist
- Verify valve V2 connects tanks B and C
- Confirm initial levels: A=9, B=5, C=8, D=1
- Apply LOW comparison adjustments: B becomes 6, C becomes 7
- Maintain A=9 and D=1 unchanged
- Ensure all values are non-negative (already satisfied)

## Cautions
- Only V2's connected tanks (B and C) are modified
- Adjustments happen simultaneously
- No negative values allowed (already validated)
- Applies only to the specified valve

Current observations and environment feedback always override this skill.