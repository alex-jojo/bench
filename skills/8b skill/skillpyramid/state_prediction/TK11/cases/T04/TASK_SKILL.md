# Valve V3 Level Prediction with EQUAL Comparison

This skill provides a step-by-step method to calculate tank levels after opening valve V3 when the comparison case is EQUAL.

## Purpose
Calculate new water levels in all four tanks after opening valve V3, using predefined delta vectors for EQUAL comparison between tanks C and D.

## Possible Strategies
1. Confirm valve V3 connects tanks C and D
2. Verify initial levels [9, 6, 6, 6] show EQUAL comparison (C=D)
3. Apply delta vector [0, -1, +1, -1] from valve-delta-rules for V3 EQUAL
4. Calculate new levels with simultaneous updates
5. Enforce minimum 0 for all tanks

## Retrieved Lessons
- Valve V3 EQUAL comparison uses delta [0, -1, +1, -1] (from valve-delta-rules)
- All four tanks must be updated simultaneously with delta vector
- Negative values must be clamped to zero

## Execution Checklist
1. Confirm valve is V3 (only active valve)
2. Verify C and D levels are equal (6=6) for EQUAL case
3. Apply delta vector [0, -1, +1, -1] to all tanks:
   - A: 9 + 0 = 9
   - B: 6 + (-1) = 5
   - C: 6 + 1 = 7
   - D: 6 + (-1) = 5
4. Confirm all values ≥ 0 (no clamping needed)
5. Output final levels [9, 5, 7, 5]

## Cautions
- Ensure delta vector matches V3 and EQUAL case
- Apply all four tank updates simultaneously
- Verify no negative values appear
- Only V3 is active; other valves remain unchanged

Current observations and environment feedback always override this skill.