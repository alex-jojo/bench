# Valve Effects Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between its assigned tanks (HIGH, EQUAL, or LOW).

## Possible Strategies
1. **Analyze Tank Comparison**: Determine the comparison (HIGH, EQUAL, or LOW) between the valve's assigned tanks.
2. **Apply Valve-Specific Effect**: Use the comparison result to trigger the valve's predefined effect (e.g., A-1, B+1 for V1 when HIGH).
3. **Clamp Values**: Ensure all tank levels remain non-negative after changes.

## Retrieved Lessons
- **Valve Effects Based on Comparison**: For V1 (A/B), HIGH (A > B) triggers A-1 and B+1; LOW (A < B) triggers A-1 and B remains unchanged. EQUAL cases are untested but must be handled per predefined rules.
- **Valve Behavior Inference from Trajectory**: V1's LOW case (A < B) reduces A by 1. V2's EQUAL case (B = C) increases C by 1. V3's LOW case (C < D) causes no change.

## Execution Checklist
- **Identify Valve and Assigned Tanks**: V1 affects A and B.
- **Compare Assigned Tanks**: A = B (EQUAL).
- **Apply Predefined Effect**: For V1 in EQUAL case, assume no changes (as per problem constraints).
- **Clamp Values**: All levels remain non-negative.

## Cautions
- **EQUAL Cases**: No observed data for V1's EQUAL case. Assume no changes unless specified.
- **Environment-Specific Rules**: The predefined effects may vary based on the benchmark's specific rules.
- **Clamping**: Ensure all tank levels are non-negative after changes.

Current observations and environment feedback always override this skill.