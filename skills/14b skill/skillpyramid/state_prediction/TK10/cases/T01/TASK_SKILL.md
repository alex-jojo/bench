# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks after opening a specified valve, based on predefined delta rules for comparison cases (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve's assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, EQUAL, or LOW)
3. Retrieve the delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to 0

## Retrieved Lessons
- **valve-comparison-delta-framework**: Provides the general process for applying valve deltas based on tank comparisons.
- **state-prediction-tk10-h07**: Confirms that for V3 in LOW (C < D), the delta is `[0, 0, 0, -1]` (D decreases by 1).
- **state-prediction-tk10-h08**: Validates that V3's LOW case applies `[0, 0, 0, -1]` to the tank levels.
- **state-prediction-tk10-h06**: Supports the same delta for V3 LOW (C < D) as observed in multiple steps.

## Execution Checklist
1. **Identify Valve Assignment**: V3 is assigned to tanks C and D.
2. **Determine Comparison Case**: Given "LOW" indicates C < D (4 < 7).
3. **Retrieve Delta Vector**: For V3 LOW, the delta is `[0, 0, 0, -1]`.
4. **Apply Delta to All Tanks**:
   - A: 4 + 0 = 4
   - B: 6 + 0 = 6
   - C: 4 + 0 = 4
   - D: 7 + (-1) = 6
5. **Clamp Negative Values**: All results are non-negative.

## Cautions
- Assumes the delta rules for V3 LOW are consistent across all observed cases (confirmed by multiple retrieved skills).
- Does not account for untested cases (e.g., V3 HIGH or EQUAL).
- Requires accurate identification of the comparison case from the initial observation.

Current observations and environment feedback always override this skill.