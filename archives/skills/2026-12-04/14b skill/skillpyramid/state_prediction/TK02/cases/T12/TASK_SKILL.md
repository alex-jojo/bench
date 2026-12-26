# Valve Adjustment Prediction for TK02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve, based on predefined adjustment rules tied to tank comparison states (LOW, EQUAL, HIGH).

## Possible Strategies
1. Identify the valve's assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the assigned tanks to determine the state (LOW, EQUAL, HIGH)
3. Apply the predefined level adjustments for the valve-comparison pair
4. Clamp any negative values to zero

## Retrieved Lessons
- From **valve-adjustment-based-on-tank-comparison**: Valve adjustments are strictly determined by the comparison state of its assigned tanks, with no cross-tank effects unless explicitly defined.
- From **state-prediction-tk02-h16**: When V1 is opened and A is LOW (A < B), A increases by +1 while other tanks remain unchanged.
- From **state-prediction-tk02-h06**: Adjustments for V1 are consistent across multiple trajectories when A is LOW.
- From **state-prediction-tk02-h04**: Only the tanks directly connected to the valve are affected, with no indirect changes to unrelated tanks.

## Execution Checklist
1. Confirm valve assignment: V1 connects A and B
2. Compare A (4) and B (8) → A is LOW (4 < 8)
3. Apply V1 adjustment for LOW state: A += 1
4. Leave B, C, D unchanged
5. Clamp values: All resulting levels are non-negative

## Cautions
- This rule applies only when A is LOW compared to B for V1. No evidence exists for EQUAL or HIGH cases.
- Assume no other tanks are affected by V1 except A and B.
- If adjustments would cause a tank to drop below zero, set it to zero.

Current observations and environment feedback always override this skill.