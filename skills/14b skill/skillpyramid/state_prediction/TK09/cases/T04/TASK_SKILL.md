# Valve Action Prediction for Water Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water levels after opening a valve (V1, V2, or V3) based on comparison cases (HIGH, EQUAL, LOW) and fixed delta vectors.

## Possible Strategies
1. Identify the valve action (V1, V2, or V3) from the task instruction.
2. Determine the comparison case (HIGH, EQUAL, LOW) by comparing the assigned tanks before opening the valve.
3. Apply the pre-defined delta vector for the valve and comparison case.
4. Clamp any negative values to zero after applying the delta.

## Retrieved Lessons
- **state-prediction-tk09-h18**: Confirms that for V3 in HIGH (C > D) case, the delta vector is `[0, 0, +1, 0]` (e.g., `[7,8,9,6]` → `[7,8,10,6]`).
- **state-prediction-tk09-h14**: Validates that for V3 in HIGH (C > D) case, the delta vector is `[0, 0, +1, 0]` (e.g., `[3,8,6,2]` → `[3,8,7,2]`).
- **state-prediction-tk09-h08**: Confirms that for V3 in HIGH (C > D) case, the delta vector is `[0, 0, +1, 0]` (e.g., `[7,4,6,3]` → `[7,4,7,3]`).

## Execution Checklist
1. **Identify Valve**: The action is `V3`, which is assigned to tanks C and D.
2. **Determine Comparison Case**: Before opening V3, compare C (7) and D (2). Since C > D, the comparison case is **HIGH**.
3. **Apply Delta Vector**: For V3 in HIGH case, the delta vector is `[0, 0, +1, 0]`.
4. **Compute New Levels**:
   - A: `8 + 0 = 8`
   - B: `7 + 0 = 7`
   - C: `7 + 1 = 8`
   - D: `2 + 0 = 2`
5. **Clamp Negatives**: All values are non-negative, so no changes needed.

## Cautions
- This skill assumes the delta vectors are fixed and do not change based on other factors (e.g., tank interactions beyond the specified valve).
- No evidence exists for V3 in EQUAL or LOW cases, so this skill applies only to the HIGH case for V3.
- If the comparison case is not HIGH (e.g., EQUAL or LOW), this skill cannot predict the outcome without additional rules.

Current observations and environment feedback always override this skill.