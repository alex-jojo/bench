# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels of four tanks after opening a specified valve (V1, V2, or V3) based on initial levels and comparison state (HIGH/EQUAL/LOW).

## Possible Strategies
1. Identify the valve's assigned tank pair (V1: A/B, V2: B/C, V3: C/D)
2. Compare the levels of the assigned tanks to determine the comparison state
3. Apply the pre-defined adjustment pattern for the valve-comparison combination
4. Clamp any negative tank levels to zero

## Retrieved Lessons
- **tank-comparison-level-adjustment**: Provides core logic for evaluating comparison states and applying base adjustments
- **state-prediction-tk10-h08**: For V2 with LOW comparison, D increases by +1 while B and C remain unchanged
- **state-prediction-tk10-h20**: Demonstrates handling of negative level clamping (set to zero if below zero)

## Execution Checklist
1. Confirm the valve action is V2
2. Verify the comparison state is LOW (B < C)
3. Apply the rule: D increases by +1, B and C remain unchanged
4. Ensure no tank levels fall below zero
5. Return the updated levels [A, B, C, D]

## Cautions
- Adjustment patterns vary by valve type and comparison state
- Only the specified valve opens; others remain inactive
- Negative levels must be clamped to zero
- Rules are based on observed trajectories and may not cover all edge cases

Current observations and environment feedback always override this skill.