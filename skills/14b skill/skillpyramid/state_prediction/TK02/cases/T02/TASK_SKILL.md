# Valve Adjustment Prediction for V2 (EQUAL Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A, B, C, D after opening valve V2 when the comparison between its connected tanks (B and C) is EQUAL.

## Possible Strategies
1. Identify that V2 connects tanks B and C
2. Confirm the comparison state is EQUAL (B == C)
3. Apply the rule from state-prediction-tk02-h13: when V2 is opened and B == C, increase C by 1
4. Clamp any negative values to zero (though not needed in this case)

## Retrieved Lessons
- From **state-prediction-tk02-h13**: When V2 is opened and B == C, increase C by 1 (e.g., step 1: [1,6,6,7] → [1,6,7,7])
- From **valve-adjustment-based-on-tank-comparison**: Only the specified valve (V2) affects levels, and changes happen simultaneously
- From **state-prediction-tk02-h04**: V2 only affects its assigned tanks (B and C) under specific comparison states

## Execution Checklist
1. Validate the valve is V2 and the comparison state is EQUAL
2. Confirm tanks B and C have equal levels (4 == 4 in this case)
3. Apply the adjustment: increase C by 1 (from 4 to 5)
4. Leave other tanks (A, B, D) unchanged
5. Ensure no tank level falls below zero (all remain non-negative)

## Cautions
- This rule only applies to the EQUAL comparison state for V2. Other states (HIGH, LOW) require different adjustments.
- No evidence exists for V2's behavior when B and C are EQUAL in other skills, but state-prediction-tk02-h13 provides the only applicable rule.
- If unexpected results occur, revalidate the comparison state and check for environment-specific overrides.

Current observations and environment feedback always override this skill.