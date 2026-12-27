# Valve Comparison Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, based on comparison rules between its assigned tanks.

## Possible Strategies
1. Identify the target valve (V1 in this case)
2. Compare the levels of tanks assigned to the valve (A vs B for V1)
3. Retrieve the corresponding delta vector from pre-defined rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- Delta vectors are fixed per valve and comparison case (HIGH/EQUAL/LOW)
- V1 affects tanks A and B; V2 affects B and C; V3 affects C and D
- Comparison is determined by left tank vs right tank levels
- Delta changes are applied simultaneously to all tanks
- The rule for V1 in HIGH case is [0, +1, 0, 0] (from state-prediction-tk08-h15)

## Execution Checklist
1. Confirm valve specification (V1 in this case)
2. Compare assigned tanks (A=4, B=2 → HIGH)
3. Determine comparison case (HIGH)
4. Retrieve delta vector for V1-HIGH: [0, +1, 0, 0]
5. Apply delta to all four tanks: 
   - A: 4 + 0 = 4
   - B: 2 + 1 = 3
   - C: 4 + 0 = 4
   - D: 2 + 0 = 2
6. Clamp all values to ≥ 0: [4, 3, 4, 2]

## Cautions
- Delta vectors are environment-specific and must be retrieved from rules
- Comparison is based on original before-state levels, not updated ones
- All changes occur simultaneously, not sequentially
- Negative values are clamped to zero, not allowed to go below zero
- This skill assumes access to a rule table mapping valves to delta vectors

Current observations and environment feedback always override this skill.