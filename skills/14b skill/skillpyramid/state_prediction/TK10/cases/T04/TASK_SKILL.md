# Valve Action Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of all four tanks (A, B, C, D) after opening a specified valve, based on tank comparisons and predefined adjustment rules.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D)
2. Compare the levels of the assigned tanks to determine the state (HIGH, EQUAL, LOW)
3. Apply the valve-specific adjustment rules for the identified state
4. Clamp any negative tank levels to 0

## Retrieved Lessons
- **tank-comparison-level-adjustment**: Provides core logic for evaluating comparisons and applying base adjustments
- **state-prediction-tk10-h08**: Contains valve-specific adjustment patterns for V1 in LOW states (A+1, C-1, D+1)
- **state-prediction-tk10-h17**: Includes validation rules for zero-bound enforcement

## Execution Checklist
1. Confirm the valve action is V1 and the comparison state is LOW (A < B)
2. Apply the adjustment: A increases by +1, C decreases by -1, D increases by +1
3. Ensure B remains unchanged
4. Clamp any negative values to 0
5. Return the updated levels [A, B, C, D]

## Cautions
- Adjustment rules are valve-specific and state-dependent; must use exact comparison state (LOW) for V1
- Zero-bound enforcement is mandatory for all tanks
- Conflicting rules from different trajectories may require additional validation

Current observations and environment feedback always override this skill.