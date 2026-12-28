# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve based on comparison cases and predefined delta vectors.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3) and its assigned tanks.
2. Determine the comparison case between the assigned tanks (EQUAL, HIGH, LOW).
3. Retrieve the delta vector for the valve and comparison case from validated rules.
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve V1 (A/B)**: For comparison case **HIGH** (A > B), delta vector is `[0, +1, 0, 0]` (e.g., [7,6,7,4] → [7,7,7,4]).
- **Valve V2 (B/C)**: For comparison case **HIGH** (B > C), delta vector is `[0, 0, -1, 0]`.
- **Valve V3 (C/D)**: For comparison case **LOW** (C < D), delta vector is `[0, 0, 0, 0]`.

## Execution Checklist
- **Identify Valve**: Confirm the active valve (V1: A/B, V2: B/C, V3: C/D).
- **Determine Comparison Case**: Compare the assigned tanks (e.g., A and B for V1).
- **Retrieve Delta Vector**: Use validated rules (e.g., `state-prediction-tk11-h14` for V1 HIGH).
- **Apply Delta**: Update all tanks with `next_state[i] = max(0, before[i] + delta[i])`.

## Cautions
- Delta vectors are applied to all tanks regardless of valve assignment.
- Conflicting rules in trajectories (e.g., V2 affecting D) may indicate data inconsistencies.
- Always clamp results to zero if negative.

Current observations and environment feedback always override this skill.