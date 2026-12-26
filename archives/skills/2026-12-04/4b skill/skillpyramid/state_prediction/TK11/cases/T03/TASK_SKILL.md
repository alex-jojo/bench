# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of all four tanks after opening a valve, based on the comparison between its assigned tanks and fixed effect rules.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Determine the comparison result (HIGH, EQUAL, LOW) between the assigned tanks.
3. Apply the valve's fixed effect based on the comparison:
   - **HIGH**: Left tank > Right tank → Specific change (e.g., right tank increases).
   - **EQUAL**: Tanks match → Specific change (e.g., right tank increases).
   - **LOW**: Left tank < Right tank → Specific change (e.g., left tank increases).
4. Apply changes simultaneously to all affected tanks.
5. Clamp any resulting tank level below zero to zero.

## Retrieved Lessons
- **valve-effects-comparison-pattern**: Use comparison results to determine valve effects.
- **state-prediction-tk11-h09**: For V2 (B & C), EQUAL comparison triggers B unchanged, C increases by 1.
- **state-prediction-tk11-h15**: Inconsistent V2 rules suggest reliance on benchmark-fixed rules.

## Execution Checklist
- **Identify valve**: V2 (B & C).
- **Check comparison**: B = C → EQUAL.
- **Apply effect**: B remains unchanged, C increases by 1.
- **Update levels**: A = 5, B = 1, C = 2, D = 1.
- **Clamp levels**: All values ≥ 0, no changes needed.

## Cautions
- Ensure comparison is between correct tanks (B & C for V2).
- Verify valve effect mapping matches benchmark rules (e.g., EQUAL for V2 increases C).
- If comparison is HIGH or LOW, adjust based on benchmark-fixed rules (e.g., HIGH: right tank increases, LOW: left tank increases).
- Current observations and environment feedback always override this skill.