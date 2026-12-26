# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a valve (V1, V2, or V3) based on the comparison between its assigned tanks.

## Possible Strategies
1. **Identify Valve and Comparison**: Determine which valve is being opened and the comparison result (HIGH, EQUAL, or LOW) between its assigned tanks.
2. **Apply Valve Effect**: Use the comparison to determine how the valve affects the relevant tanks.
3. **Simultaneous Updates**: Apply all changes at once and clamp negative values to zero.

## Retrieved Lessons
- **Valve Effect Determination**: For V1 (A/B), a LOW comparison (A < B) causes B to increase by 1 while A remains unchanged.
- **Simultaneous Application**: All changes from a single valve opening occur together.
- **Clamping**: Negative tank levels are set to zero.

## Execution Checklist
1. **Compare Assigned Tanks**: For V1, compare A (2) and B (5). Since A < B, the comparison is LOW.
2. **Apply V1 Effect**: B increases by 1 (5 → 6). A remains unchanged (2). C and D are unaffected.
3. **Validate Levels**: All tanks are non-negative, so no clamping is needed.
4. **Output Result**: Final levels are [A=2, B=6, C=7, D=5].

## Cautions
- Ensure the comparison is between the correct tanks for the valve (A/B for V1).
- Only apply effects to tanks directly assigned to the valve.
- Conflicting or untested cases (e.g., V2's LOW effect on D) are not addressed here.
- Current observations and environment feedback always override this skill.