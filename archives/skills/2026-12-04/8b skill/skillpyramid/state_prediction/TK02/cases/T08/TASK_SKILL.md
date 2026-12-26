# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on the comparison state between its connected tanks.

## Possible Strategies
1. **Identify the connected tanks** for the specified valve (V3 connects C and D).
2. **Compare the levels** of the connected tanks (C and D) using the provided comparison metric (EQUAL).
3. **Apply the fixed adjustment pattern** for the specified valve and comparison state:
   - For **EQUAL**: Increase the left tank (C) by 1, leave the right tank (D) unchanged.
4. **Simultaneously update all tanks** with the adjustments, ensuring no level drops below zero.

## Retrieved Lessons
- **Valve Adjustment Rules**: Opening V3 increases the left tank (C) by 1 when the comparison is EQUAL, as per the valve-comparison-adjustment-pattern. Other skills (e.g., state-prediction-tk02-h08) may conflict, but the problem context specifies fixed adjustments per comparison case.
- **Non-Negative Clamping**: If any tank level drops below zero, set it to zero. This is implicitly enforced in the adjustment rules.

## Execution Checklist
- **Input Validation**: Confirm the initial levels [A, B, C, D] and the valve action (V3).
- **Comparison Check**: Verify that the comparison between C and D is EQUAL (C = D).
- **Adjustment Application**:
  - **C**: Increase by 1 (9 → 10).
  - **D**: No change (9 → 9).
  - **A and B**: Remain unchanged (2 → 2, 8 → 8).
- **Clamping**: Ensure all levels are non-negative (already satisfied in this case).

## Cautions
- **Assumption of Fixed Rules**: The adjustment for EQUAL comparisons assumes the valve-comparison-adjustment-pattern is correct. Conflicting rules in other skills (e.g., state-prediction-tk02-h08) may exist but are not validated for this case.
- **No Indirect Effects**: Only the connected tanks (C and D) are affected. Other tanks (A and B) remain unchanged.

Current observations and environment feedback always override this skill.