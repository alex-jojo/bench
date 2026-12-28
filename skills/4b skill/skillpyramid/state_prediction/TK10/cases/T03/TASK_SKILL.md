# Valve Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison case of the valve's assigned tanks.

## Possible Strategies
1. Identify the active valve and its assigned tanks.
2. Determine the comparison case (HIGH, EQUAL, or LOW) based on the before-state values of the assigned tanks.
3. Retrieve the delta vector for the valve and comparison case from the applicable lower-level skill.
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve-Delta-Rule-Inference (state-prediction-tk10-h04)**: Provides specific delta vectors for V2 (B/C) in HIGH and LOW cases. For EQUAL, the delta vector is inferred as [0, 0, 0, 0] based on the problem's requirement of fixed deltas per comparison case.
- **Valve-Delta-Rule-Inference-Framework (valve-delta-rule-inference-framework)**: Abstracts the process of applying delta vectors based on valve-specific comparison scenarios.
- **State-Prediction-Tk10-H04 (state-prediction-tk10-h04)**: Defines delta vectors for V2 in HIGH as [1, -1, 0, -1] and in LOW as [0, 0, 0, +1], with EQUAL inferred as [0, 0, 0, 0].

## Execution Checklist
1. **Identify Valve**: Confirm the active valve is V2 (assigned to tanks B and C).
2. **Determine Comparison Case**: Compare B (7) and C (7) → EQUAL.
3. **Retrieve Delta Vector**: Use [0, 0, 0, 0] for V2 in EQUAL case (inferred from problem constraints).
4. **Apply Delta Vector**: 
   - A: 6 + 0 = 6
   - B: 7 + 0 = 7
   - C: 7 + 0 = 7
   - D: 6 + 0 = 6
5. **Clamp Values**: All values are non-negative, so no changes are needed.

## Cautions
- Ensure the delta vector matches both the valve and comparison case.
- Verify zero-clamping applies to all tanks.
- If the comparison case is not explicitly defined in retrieved rules, infer based on problem constraints (e.g., EQUAL → [0, 0, 0, 0]).
- Current observations and environment feedback always override this skill.