# Valve Impact Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on predefined comparison-adjustment rules. The adjustment depends on the comparison between connected tanks (HIGH, EQUAL, LOW) and the valve type.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the specified valve (V1: A-B, V2: B-C, V3: C-D).
2. **Evaluate Comparison**: Compare the levels of the connected tanks to determine if the comparison is HIGH, EQUAL, or LOW.
3. **Apply Valve-Specific Rules**: Use the predefined rules for the valve type and comparison to adjust the tank levels.
4. **Simultaneous Adjustments**: Apply all adjustments at once, ensuring no tank level drops below zero.

## Retrieved Lessons
- **Valve V1 (A-B)**: 
  - **LOW (A < B)**: Decrease B by 1.
  - **HIGH (A > B)**: Increase A by 1.
  - **EQUAL**: No change.
- **Valve V2 (B-C)**: 
  - **LOW (B < C)**: Decrease C by 1.
  - **HIGH (B > C)**: Decrease B by 1.
  - **EQUAL**: No change.
- **Valve V3 (C-D)**: 
  - **LOW (C < D)**: Decrease D by 1.
  - **HIGH (C > D)**: Decrease C by 1.
  - **EQUAL**: No change.

## Execution Checklist
- **Input Validation**: Confirm the current levels are in [A, B, C, D] order and the valve is V1, V2, or V3.
- **Comparison Check**: For V1, compare A and B. Since the comparison is LOW (A < B), apply the rule to decrease B by 1.
- **Adjustment Application**: 
  - A remains unchanged (4).
  - B decreases by 1 (6 → 5).
  - C and D remain unchanged (7 and 7).
- **Clamping**: Ensure all levels are non-negative. No clamping needed here.
- **Output**: Return the updated levels [4, 5, 7, 7].

## Cautions
- **Rule Consistency**: Ensure the adjustment rules align with the specified valve and comparison. Conflicts in rules (e.g., differing adjustments for V1's LOW case) should be resolved by prioritizing the most relevant skill.
- **Simultaneous Changes**: Apply all adjustments at once to avoid partial updates.
- **Clamping**: Always clamp levels below zero to zero, even if not explicitly needed in this case.

Current observations and environment feedback always override this skill.