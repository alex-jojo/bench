# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on tank comparisons and predefined adjustment rules.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D)
2. Compare the levels of the assigned tanks to determine HIGH, EQUAL, or LOW
3. Apply valve-specific adjustment rules for the identified comparison state
4. Clamp any negative tank levels to 0

## Retrieved Lessons
- **tank-comparison-level-adjustment**: Evaluates tank comparisons and applies base level changes based on valve assignment.
- **state-prediction-tk10-h08**: For V2, when B > C (HIGH), no explicit rule exists in observed data, but V2-HIGH is an unresolved case requiring further validation.
- **state-prediction-tk10-h20**: For V2-HIGH, observed rule: A increases by 1, B decreases by 1, D decreases by 1 (confirmed in step 7 of H20).

## Execution Checklist
1. Confirm valve assignment:
   - V2 connects tanks B and C
2. Compare B and C levels:
   - B = 8, C = 4 → B > C → HIGH
3. Apply V2-HIGH adjustment rule from H20:
   - A increases by 1
   - B decreases by 1
   - D decreases by 1
   - C remains unchanged
4. Clamp levels to non-negative values (not needed here)
5. Final levels:
   - A: 6 + 1 = 7
   - B: 8 - 1 = 7
   - C: 4 (unchanged)
   - D: 5 - 1 = 4

## Cautions
- Adjustment rules for V2-HIGH are based on limited evidence (H20 step 7) and may not be universally applicable.
- Conflicting rules exist in other trajectories (e.g., H10 suggests V2-HIGH only affects B).
- Untested scenarios (e.g., V2-HIGH with different initial levels) may require additional validation.

Current observations and environment feedback always override this skill.