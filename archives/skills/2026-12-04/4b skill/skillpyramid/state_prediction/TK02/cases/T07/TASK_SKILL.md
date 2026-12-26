# Valve V3 Low Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 when the comparison between tanks C and D is LOW.

## Possible Strategies
1. Compare the levels of tanks C and D to determine the valve's effect.
2. Apply the specific change for V3 when the comparison is LOW (C < D).
3. Update the tank levels simultaneously and ensure no tank levels drop below zero.

## Retrieved Lessons
- **Valve V3 effect when C < D (LOW):** C decreases by 1, while tanks A, B, and D remain unchanged (state-prediction-tk02-h14).
- **Consistent application of comparison-based valve effects:** Only the tank specified in the valve's assigned pair is modified (valve-comparison-pattern).

## Execution Checklist
- **Current Tank Levels:** [A, B, C, D] = [9, 6, 7, 9]
- **Valve Active:** V3
- **Comparison Result:** LOW (C < D)
- **Apply V3 Effect:** C decreases by 1 → C = 7 - 1 = 6
- **Final Levels:** [A, B, C, D] = [9, 6, 6, 9]

## Cautions
- Only tank C is modified when V3 is opened with a LOW comparison (C < D).
- Ensure no tank levels go below zero after applying changes.
- This skill assumes the comparison is LOW and only applies to V3. Other valves are inactive.