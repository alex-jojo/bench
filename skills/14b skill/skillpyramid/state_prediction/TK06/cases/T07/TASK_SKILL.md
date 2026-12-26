# Valve Action Prediction for V2 Equal Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening valve V2 when tanks B and C are equal in level.

## Possible Strategies
1. Identify valve V2's assigned tanks (B and C)
2. Confirm the comparison case is EQUAL (B = C)
3. Apply the predefined delta vector for V2 EQUAL case
4. Clamp any negative values to zero

## Retrieved Lessons
- From state-prediction-tk06-h08: V2 EQUAL case shows a supported delta of [+1, 0, 0, 0] (increases A by 1, no change to others)
- From valve-action-rules-based-on-tank-comparison-cases: Delta vectors are valve-specific and must be applied to all four tanks simultaneously
- From valve-action-abstract-pattern-based-on-comparison-cases: Changes are applied to all tanks, with special attention to the valve's assigned tanks

## Execution Checklist
1. Confirm the action is V2 and the comparison case is EQUAL
2. Retrieve the delta vector for V2 EQUAL case (observed as [+1, 0, 0, 0])
3. Apply the delta vector to all four tanks:
   - A: 5 + 1 = 6
   - B: 5 + 0 = 5
   - C: 5 + 0 = 5
   - D: 8 + 0 = 8
4. Clamp any negative values to zero (not needed in this case)
5. Return the final state [6, 5, 5, 8]

## Cautions
- The EQUAL case for V2 has conflicting observations in some skills, but [+1, 0, 0, 0] is the most supported pattern
- Only the specified valve (V2) is active; other valves remain closed
- All tank level changes must be applied simultaneously

Current observations and environment feedback always override this skill.