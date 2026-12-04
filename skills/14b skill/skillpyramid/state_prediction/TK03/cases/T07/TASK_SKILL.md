# Valve Adjustment Prediction for V1 (LOW)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 when the comparison between its assigned tanks (A and B) is LOW (A < B).

## Possible Strategies
1. Identify valve V1's assigned tanks (A and B)
2. Confirm the comparison state is LOW (A < B)
3. Apply the observed adjustment pattern for V1 in LOW state: increase B by 1, decrease D by 1
4. Clamp any negative levels to zero
5. Leave tanks A and C unchanged

## Retrieved Lessons
- From "state-prediction-tk03-h19": When V1 is opened and A < B (LOW), B increases by 1 and D decreases by 1 (observed in trajectory H19 step 7: [0,9,5,6] → [0,10,5,5])
- From "state-prediction-tk03-h20": V1's LOW case consistently increases B by 1 in tested scenarios
- From "valve-comparison-adjustment-pattern": Changes are deterministic and depend solely on the comparison state of the assigned tanks

## Execution Checklist
1. Verify valve assignment: V1 connects tanks A and B
2. Confirm comparison state: Check if A < B (LOW)
3. Apply adjustment:
   - B = B + 1
   - D = D - 1
   - A and C remain unchanged
4. Clamp any negative values to zero
5. Return final levels [A, B, C, D]

## Cautions
- This pattern is derived from observed examples and may not generalize to all scenarios
- Only applies when V1 is the sole active valve
- No evidence exists for V1's behavior in EQUAL or HIGH states
- Always validate against known examples when possible

Current observations and environment feedback always override this skill.