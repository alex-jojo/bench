# Valve Action Prediction for V3 EQUAL Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening valve V3 when tanks C and D are equal, using predefined delta vectors from a rule table.

## Possible Strategies
1. Identify valve V3 and its assigned tanks (C and D)
2. Confirm the EQUAL comparison case (C = D)
3. Retrieve the delta vector from the rule table for V3-EQUAL
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From `valve-action-rules-based-on-tank-comparison-cases`: Delta vectors are valve-specific and must be retrieved from a rule table based on the comparison case.
- From `state-prediction-tk06-h05`: V3's LOW and HIGH cases have specific delta patterns, but EQUAL case requires rule table lookup.
- From `valve-action-framework-based-on-comparison-cases`: Changes to all tanks must be applied simultaneously with zero-clamping.

## Execution Checklist
1. Verify the action is V3 and the comparison case is EQUAL (C = D)
2. Retrieve the delta vector from the rule table for V3-EQUAL
3. Apply the delta vector to all four tanks in [A, B, C, D] order
4. Clamp any resulting negative values to zero
5. Return the final state [A', B', C', D']

## Cautions
- Requires access to the rule table for V3-EQUAL delta vector
- Assumes no concurrent valve operations
- Must explicitly handle zero-clamping for negative values
- EQUAL case behavior for V3 is less documented than HIGH/LOW cases

Current observations and environment feedback always override this skill.