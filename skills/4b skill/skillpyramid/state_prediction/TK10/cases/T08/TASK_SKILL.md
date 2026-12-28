# Valve Delta Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after activating a specific valve based on a comparison case between its assigned tanks.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its assigned tanks.
2. Determine the comparison case (HIGH, EQUAL, or LOW) between the valve's assigned tanks using the before-state values.
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve-Delta-Rule-Inference-Framework**: Abstracts the process of identifying valves, comparison cases, and delta vectors.
- **Valve-Delta-Rule-Inference**: Provides a structured workflow for applying delta vectors based on valve-specific comparison scenarios.
- **State-Prediction-Tk10-H04**: Defines delta vectors for V2 in HIGH and other cases, with notes on inconsistencies.
- **State-Prediction-Tk10-H19**: Specifies a delta vector of [0, 0, 0, +1] for V2 in LOW comparison case.

## Execution Checklist
1. **Identify Valve**: Confirm the active valve is V2 (assigned to tanks B and C).
2. **Determine Comparison Case**: Compare B (6) and C (7). Since 6 < 7, the comparison case is LOW.
3. **Retrieve Delta Vector**: From state-prediction-tk10-h19, the delta vector for V2 in LOW is [0, 0, 0, +1].
4. **Apply Delta Vector**: 
   - A: 8 + 0 = 8
   - B: 6 + 0 = 6
   - C: 7 + 0 = 7
   - D: 10 + 1 = 11
5. **Clamp Negative Values**: All values are non-negative, so no clamping is needed.

## Cautions
- Ensure the delta vector matches the valve's assigned tanks and comparison case.
- Verify that all updates are applied simultaneously and clamped to zero.
- Cross-check delta vectors with multiple retrieved skills to resolve conflicts (e.g., inconsistencies in V2's LOW case).
- Current observations and environment feedback always override this skill.