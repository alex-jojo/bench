# Valve Action Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for valve V2 actions based on tank comparison states (HIGH, LOW, EQUAL).

## Possible Strategies
1. Identify V2's assigned tanks (B and C)
2. Compare B and C levels to determine state (LOW in this case)
3. Apply the predefined change pattern for V2 in LOW state
4. Clamp negative values to zero

## Retrieved Lessons
- From `valve-action-rules-based-on-tank-comparison-states`: Valve actions are determined by comparing assigned tanks and applying predefined changes based on the comparison state.
- From `state-prediction-tk12-h09`: For V2 in LOW state (B < C), the change pattern is [0, 0, +1, -1] (B/C unchanged, C+1, D-1).
- From `state-prediction-tk12-h14`: Confirms V2 LOW state behavior with C increasing and D decreasing.

## Execution Checklist
1. Confirm V2 is assigned to tanks B and C
2. Verify comparison state is LOW (B < C)
3. Apply change pattern: 
   - A remains unchanged
   - B remains unchanged
   - C increases by 1
   - D decreases by 1
4. Clamp any negative values to zero
5. Final levels: [5, 0, 11, 4]

## Cautions
- This solution assumes the observed rule from h09 applies to this case, as no other rules for V2 LOW were found in retrieved skills.
- No evidence exists for alternative change patterns in untested scenarios.
- All changes must be applied simultaneously, with no intermediate steps.

Current observations and environment feedback always override this skill.