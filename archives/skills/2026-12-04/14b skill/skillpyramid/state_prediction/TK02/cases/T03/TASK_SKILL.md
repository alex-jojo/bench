# Valve Adjustment Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the new water levels in tanks A, B, C, D after opening a specific valve (V1, V2, or V3) based on the comparison state (LOW, EQUAL, HIGH) between the valve's connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison state (LOW, EQUAL, HIGH) between the connected tanks
3. Apply the predefined adjustment pattern for the valve-comparison pair
4. Enforce non-negative constraints on all tank levels

## Retrieved Lessons
- **valve-adjustment-based-on-tank-comparison** provides the core logic for applying adjustments based on comparison states.
- **state-prediction-tk02-h13** defines specific rules for V1 when the comparison is EQUAL (increase A by 1).
- **state-prediction-tk02-h04** clarifies V1 connects tanks A and B.
- **state-prediction-tk02-h16** and **state-prediction-tk02-h06** provide context for valve behavior under different comparison states, though they lack explicit rules for EQUAL comparisons in some cases.

## Execution Checklist
1. Confirm the valve to open (V1) and its connected tanks (A and B)
2. Verify the comparison state (EQUAL) between A and B
3. Apply the adjustment rule from **state-prediction-tk02-h13** for V1 when A and B are EQUAL:
   - Increase A by 1
   - Leave B, C, D unchanged
4. Enforce non-negative constraint: Set any negative level to 0
5. Return the final levels [A', B', C', D']

## Cautions
- Adjustment patterns are task-specific and must be applied exactly as defined in the retrieved skills.
- Only the specified valve opens; other valves remain inactive.
- If no rule exists for a specific valve-comparison pair, the adjustment is undefined and requires further observation.
- The non-negative constraint must be applied after all adjustments.

Current observations and environment feedback always override this skill.