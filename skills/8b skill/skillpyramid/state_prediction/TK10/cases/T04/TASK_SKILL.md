# Valve Delta Application for V1 LOW Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening valve V1 with a LOW comparison by applying the correct delta vector to all four tanks in parallel.

## Possible Strategies
1. Confirm valve action is V1
2. Verify comparison_case is LOW based on initial A < B
3. Retrieve delta vector from rules['V1']['LOW']
4. Apply delta to all tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- The delta vector for V1 LOW is [0, -1, 0, +1] based on observed examples where B decreases by 1 and D increases by 1.
- All four tanks must be updated simultaneously with the delta vector.
- Levels are clamped to zero if negative.

## Execution Checklist
1. Confirm valve is V1
2. Check A < B (4 < 6) to confirm LOW comparison
3. Apply delta vector [0, -1, 0, +1] to all tanks:
   - A: 4 + 0 = 4
   - B: 6 + (-1) = 5
   - C: 7 + 0 = 7
   - D: 7 + 1 = 8
4. Verify all values are non-negative

## Cautions
- Assumes the delta vector [0, -1, 0, +1] is correct for V1 LOW
- Requires exact comparison case matching
- No partial updates; all deltas are applied at once

Current observations and environment feedback always override this skill.