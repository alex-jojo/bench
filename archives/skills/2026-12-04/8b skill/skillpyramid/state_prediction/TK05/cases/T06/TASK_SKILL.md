# Valve Effect Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between its connected tanks (HIGH, EQUAL, or LOW). Applies predefined adjustment rules for each valve-comparison combination.

## Possible Strategies
1. **Identify Valve and Connections**: Determine which tanks are connected to the target valve (V1: A-B, V2: B-C, V3: C-D).
2. **Evaluate Comparison**: Compare the left and right tanks of the valve (e.g., A vs. B for V1) to determine if the comparison is HIGH, EQUAL, or LOW.
3. **Apply Valve-Specific Rules**: Use the predefined adjustment rules for the valve and comparison case:
   - **V1 (A-B)**:
     - **HIGH (A > B)**: A decreases by 1, B increases by 1.
     - **LOW (A < B)**: A increases by 1, B decreases by 1.
     - **EQUAL (A = B)**: No change (untested).
   - **V2 (B-C)**:
     - **HIGH (B > C)**: C increases by 1.
     - **LOW (B < C)**: B increases by 1.
     - **EQUAL (B = C)**: No change (untested).
   - **V3 (C-D)**:
     - **HIGH (C > D)**: D decreases by 1.
     - **LOW (C < D)**: C increases by 1.
     - **EQUAL (C = D)**: No change (untested).
4. **Simultaneous Updates**: Adjust all affected tanks' levels at once.
5. **Clamp to Zero**: Set any negative levels to zero.

## Retrieved Lessons
- **tank-comparison-adjustment**: Ensures adjustments are based on pairwise comparisons and applied simultaneously.
- **state-prediction-tk05-h18**: Defines specific rules for V1, V2, and V3 based on observed cases.
- **state-prediction-tk05-h12**: Emphasizes applying only the specified valve's rules and clamping levels to zero.

## Execution Checklist
- **Verify Valve and Connection**: Confirm the valve (V1) connects tanks A and B.
- **Check Comparison**: A (5) > B (2) → HIGH.
- **Apply Rule for V1-HIGH**: A decreases by 1 (5 → 4), B increases by 1 (2 → 3). C and D remain unchanged (3 and 6).
- **Clamp Levels**: All levels are non-negative; no clamping needed.
- **Output Result**: [4, 3, 3, 6].

## Cautions
- **Unverified Cases**: EQUAL comparisons for all valves are untested and may behave differently.
- **Rule Scope**: Only the specified valve's rules are applied. Other valves remain inactive.
- **Consistency**: Ensure adjustments are applied simultaneously and clamped to zero if necessary.

Current observations and environment feedback always override this skill.