# Predict Valve Levels for V2 with LOW Comparison

## Purpose
Predict the water levels in all four tanks after opening valve V2 with a LOW comparison case, applying standardized delta vectors to all tanks simultaneously.

## Possible Strategies
1. **Identify Valve and Comparison Case**: Confirm V2 is the active valve and determine the comparison between B and C.
2. **Retrieve Delta Vector**: Use the rule for V2-LOW comparison to get the delta vector.
3. **Apply Delta Vector**: Update all tanks using the delta vector, ensuring no tank level drops below zero.

## Retrieved Lessons
- **Delta Vector Application**: Use the shared `apply-delta-vector-based-on-comparison` skill to apply deltas to all tanks simultaneously.
- **Valve-Specific Rules**: For V2-LOW, the delta vector is `[+1, 0, -1, -1]` as defined in `state-prediction-tk06-h05`.

## Execution Checklist
- **Valve Identification**: Confirm the action is V2.
- **Comparison Case**: Verify B (2) < C (4) for LOW.
- **Delta Vector**: Apply `[+1, 0, -1, -1]` to [A, B, C, D].
- **Clamping**: Ensure all levels are non-negative (e.g., D = max(0, 0 - 1)).

## Cautions
- Ensure the delta vector applies to all tanks, not just connected ones.
- Verify the comparison is between B and C for V2.
- Clamp negative values to zero as specified.

Current observations and environment feedback always override this skill.