# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between its assigned tanks (HIGH, EQUAL, or LOW).

## Possible Strategies
1. **Identify Valve and Connected Tanks**: Determine which valve is being opened (V1: A/B, V2: B/C, V3: C/D) and its assigned tanks.
2. **Compare Assigned Tanks**: Evaluate the comparison (HIGH, EQUAL, or LOW) between the valve's assigned tanks.
3. **Apply Valve Effect**: Use the comparison result to trigger the valve's predefined effect (e.g., C increases by 1 for V2 when B < C).
4. **Clamp Values**: Ensure all tank levels remain non-negative after changes.

## Retrieved Lessons
- **Valve Effects Based on Comparison**: Valve effects are strictly tied to the comparison between its connected tanks, with changes applied simultaneously (valve-effects-comparison-based).
- **V2 Behavior**: When B < C (LOW), B remains unchanged and C increases by 1 (state-prediction-tk05-h13).
- **Comparison Interpretation**: LOW means the left tank (B) is smaller than the right tank (C) (state-prediction-tk05-h07).

## Execution Checklist
1. **Identify Valve**: Confirm the valve to open (V2 in this case).
2. **Determine Connected Tanks**: V2 is connected to tanks B and C.
3. **Compare Tanks**: Check if B < C (LOW). Given starting levels [3, 7, 10, 2], B=7 and C=10 → B < C (LOW).
4. **Apply Effect**: Increase C by 1 (as per V2's LOW comparison rule).
5. **Clamp Values**: All levels remain non-negative, so no clamping is needed.

## Cautions
- Ensure the comparison direction is correctly interpreted (LOW = B < C, HIGH = B > C).
- Verify that the valve-specific effect rules are applied to the correct tanks.
- If the comparison is EQUAL or HIGH, follow the corresponding rules from retrieved skills (e.g., V2's HIGH case is untested but may involve different changes).
- Current observations and environment feedback always override this skill.