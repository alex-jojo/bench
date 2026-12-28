# Valve Operation Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve based on comparison-case-specific delta rules.

## Possible Strategies
1. **Identify the Valve**: Determine which valve is being opened (V1, V2, or V3).
2. **Determine Comparison Case**: Compare the assigned tanks of the valve before opening to determine LOW, EQUAL, or HIGH.
3. **Retrieve Delta Vector**: Use the valve's predefined delta vector based on the comparison case.
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector, clamping any negative values to zero.
5. **Output Result**: Return the new tank levels after applying the delta.

## Retrieved Lessons
- **Valve V3 (C-D) with EQUAL comparison**: Delta vector `[-1, 0, -1, 0]` (from `state-prediction-tk03-h01`).
- **Consistent Delta Application**: All four tanks are updated simultaneously, even if only two are directly involved (from `valve-delta-rules-based-on-comparison-cases`).
- **Clamping to Zero**: Negative tank levels are clamped to zero (from `valve-delta-rules-based-on-comparison-cases`).

## Execution Checklist
- **Identify Valve**: The action specifies "V3".
- **Determine Comparison Case**: Tanks C and D are compared. Since C = D (7 = 7), the comparison case is EQUAL.
- **Retrieve Delta Vector**: For V3 with EQUAL comparison, the delta vector is `[-1, 0, -1, 0]`.
- **Apply Delta**:
  - A: `1 + (-1) = 0` → clamped to 0
  - B: `9 + 0 = 9`
  - C: `7 + (-1) = 6`
  - D: `7 + 0 = 7`
- **Output Result**: New levels `[0, 9, 6, 7]`.

## Cautions
- Delta rules depend on exact comparison case and valve assignment; clamping is required for negative values.
- Unverified rules for other comparison cases (e.g., V3 HIGH) may not apply here.
- Always verify delta vectors against the most specific retrieved skill (e.g., `state-prediction-tk03-h01` for V3 EQUAL).