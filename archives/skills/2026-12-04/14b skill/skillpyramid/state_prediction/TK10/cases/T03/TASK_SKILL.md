# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks after opening a specified valve (V1, V2, or V3), based on the comparison state of the connected tanks and predefined adjustment rules.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D)
2. Compare the levels of the assigned tanks to determine the comparison state (HIGH, EQUAL, LOW)
3. Apply the valve-specific adjustment rules for the identified comparison state
4. Clamp any negative tank levels to 0

## Retrieved Lessons
- **tank-comparison-level-adjustment**: Evaluates tank comparisons and applies base level changes based on valve assignment
- **state-prediction-tk10-h08**: For V2 with EQUAL comparison, B decreases by 1 and D increases by 1
- **state-prediction-tk10-h10**: Confirms V2 adjustment rules should be applied to the B/C pair

## Execution Checklist
1. Confirm the valve action (V2 in this case)
2. Identify the connected tanks (B and C for V2)
3. Verify the comparison state (EQUAL as given)
4. Apply the rule: For V2 EQUAL, B decreases by 1, D increases by 1
   - A and C remain unchanged
   - Clamp values to 0 if negative
5. Calculate new levels:
   - A: 6 (unchanged)
   - B: 7 - 1 = 6
   - C: 7 (unchanged)
   - D: 6 + 1 = 7

## Cautions
- Adjustment patterns depend on specific valve/comparison pairs not explicitly provided in all cases
- Conflicting rules exist in some retrieved skills (e.g., h20 vs h08 for V2 EQUAL)
- Only the rules explicitly validated in the current instance's trajectory (TK10) should be applied

Current observations and environment feedback always override this skill.