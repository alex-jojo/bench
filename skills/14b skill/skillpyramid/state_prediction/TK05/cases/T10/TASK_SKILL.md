# Valve Action Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks after opening a specific valve, based on the comparison state between the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the left and right tank levels to determine the comparison state (HIGH, EQUAL, LOW)
3. Apply the valve-specific change pattern for the observed comparison state
4. Clamp any negative values to zero

## Retrieved Lessons
- From "valve-action-comparison-based": Valve-specific changes depend on comparison state (HIGH/EQUAL/LOW) and must be applied simultaneously
- From "state-prediction-tk05-h02": For V3 HIGH (C > D), B and D decrease by 1
- From "state-prediction-tk05-h06": V3 HIGH causes B-1 and D-1
- From "state-prediction-tk05-h08": V3 HIGH results in B-1 and D-1

## Execution Checklist
1. Confirm valve assignment: V3 operates on tanks C and D
2. Verify comparison state: C (7) > D (4) → HIGH
3. Apply V3 HIGH pattern: 
   - B = 4 → 4 - 1 = 3
   - D = 4 → 4 - 1 = 3
   - A and C remain unchanged (2 and 7)
4. Clamp values: All results (2, 3, 7, 3) are non-negative

## Cautions
- Only the specified valve (V3) is active; other valves remain closed
- Changes must be applied simultaneously, not sequentially
- Negative values are clamped to zero (not shown in this case)
- Patterns are specific to valve-comparison combinations

Current observations and environment feedback always override this skill.