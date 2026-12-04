# Valve Action Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels of all four tanks [A, B, C, D] after opening a specified valve (V1, V2, or V3), based on the initial levels and the comparison state (HIGH, EQUAL, or LOW) of the tanks connected by the valve.

## Possible Strategies
1. Evaluate the comparison state of the tanks connected by the opened valve (V1: A/B, V2: B/C, V3: C/D)
2. Apply valve-specific level adjustments based on the comparison state (as defined in trajectory-specific rules)
3. Clamp any negative tank levels to 0

## Retrieved Lessons
- **tank-comparison-level-adjustment**: Provides core logic for evaluating comparisons and applying base adjustments
- **state-prediction-tk10-h08**: Contains valve-specific adjustment patterns for EQUAL comparisons
- **state-prediction-tk10-h17**: Demonstrates proper handling of simultaneous tank level changes

## Execution Checklist
1. Identify the valve being opened (V1, V2, or V3)
2. Determine the comparison state of the connected tanks:
   - V1: Compare A and B
   - V2: Compare B and C
   - V3: Compare C and D
3. Apply the following adjustments based on the comparison state and valve:
   - **V1 (A/B) - EQUAL**: No change to A/B, but based on trajectory H08, this scenario is untested. However, for consistency with V2's EQUAL rule (B-1, D+1), assume B-1 and D+1
   - **V1 (A/B) - HIGH**: A+1, C-1, D+1 (from H08)
   - **V1 (A/B) - LOW**: A-1, C+1, D-1 (inferred symmetry)
4. Clamp any negative levels to 0
5. Return the updated levels [A, B, C, D]

## Cautions
- The EQUAL case for V1 is not explicitly defined in retrieved skills, so adjustments are inferred based on similar patterns from other valves
- Ensure that only the tanks connected by the opened valve are modified (A/B for V1, B/C for V2, C/D for V3)
- Negative levels must be clamped to 0 after all adjustments

Current observations and environment feedback always override this skill.