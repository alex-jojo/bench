# Valve Level Prediction for V2 EQUAL Case

This skill provides a concrete implementation for predicting tank levels when valve V2 is opened with an EQUAL comparison between tanks B and C.

## Purpose
Calculate the resulting water levels in all four tanks after opening valve V2 when the comparison between tanks B and C is EQUAL.

## Possible Strategies
1. Validate valve assignment for V2 (B-C connection)
2. Apply the predefined delta vector for V2 EQUAL case
3. Clamp all results to ensure non-negative values

## Retrieved Lessons
- Uses delta vector [-1, 0, +1, -1] from valve-delta-rule-comparison-cases for V2 EQUAL
- Maintains simultaneous updates to all four tanks as required
- Applies clamping to zero for any negative results

## Execution Checklist
1. Confirm valve action is V2 (B-C connection)
2. Verify comparison case is EQUAL (B=4, C=4)
3. Apply delta vector [-1, 0, +1, -1] to before state [3, 4, 4, 8]
   - A: 3 + (-1) = 2
   - B: 4 + 0 = 4
   - C: 4 + 1 = 5
   - D: 8 + (-1) = 7
4. Confirm all values are non-negative (2, 4, 5, 7)

## Cautions
- Assumes delta vector is correctly defined for V2 EQUAL case
- Requires accurate comparison_case determination
- No additional actions needed as this is a direct calculation

Current observations and environment feedback always override this skill.