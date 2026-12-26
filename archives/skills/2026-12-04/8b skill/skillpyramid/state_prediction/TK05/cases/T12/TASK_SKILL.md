# Valve Effect Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between its connected tanks and predefined adjustment rules.

## Possible Strategies
1. **Identify Valve and Comparison**: Determine which valve is being opened and the comparison result (HIGH, EQUAL, LOW) between its connected tanks.
2. **Apply Valve-Specific Rules**: Use the predefined adjustment rules for the valve and comparison type.
3. **Simultaneous Updates**: Adjust all affected tanks' levels simultaneously.
4. **Clamp to Zero**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V1 (A-B)**: 
  - **LOW (A < B)**: A increases by 1, B decreases by 1 (based on state-prediction-tk05-h18).
  - **HIGH (A > B)**: A decreases by 1, B increases by 1.
  - **EQUAL (A = B)**: No change (untested).
- **Valve V2 (B-C)**: 
  - **LOW (B < C)**: B increases by 1, C remains unchanged.
  - **HIGH (B > C)**: C increases by 1, B remains unchanged.
  - **EQUAL (B = C)**: No change (untested).
- **Valve V3 (C-D)**: 
  - **LOW (C < D)**: C increases by 1, D remains unchanged.
  - **HIGH (C > D)**: D increases by 1, C remains unchanged.
  - **EQUAL (C = D)**: No change (untested).

## Execution Checklist
1. **Verify Comparison**: Confirm the comparison type (LOW) between connected tanks (A and B for V1).
2. **Apply Adjustment**: 
   - For **LOW** comparison on V1: 
     - Tank A increases by 1.
     - Tank B decreases by 1.
     - Tanks C and D remain unchanged.
3. **Simultaneous Changes**: Update all affected tanks' levels at once.
4. **Clamp to Zero**: Ensure no tank level is below zero (not applicable in this case).

## Cautions
- **Assumption**: The comparison is correctly identified as LOW between A and B.
- **Unresolved Cases**: EQUAL comparisons for all valves remain untested and should not be assumed.
- **Simultaneous Updates**: Ensure all changes are applied at once to maintain consistency.
- **Clamping**: Although not needed here, ensure levels are clamped to zero if negative in other scenarios.

Current observations and environment feedback always override this skill.