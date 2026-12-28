# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after a single valve operation, applying fixed delta vectors based on the comparison between the valve's associated tanks.

## Possible Strategies
1. **Identify the valve** (V1, V2, or V3) and its associated tanks.
2. **Compare the valve's associated tanks** (V1: A/B, V2: B/C, V3: C/D) to determine the comparison case (HIGH, EQUAL, or LOW).
3. **Retrieve the delta vector** for the valve and comparison case from the rules.
4. **Apply the delta vector** to all four tanks simultaneously.
5. **Clamp negative values to zero** after applying the delta.

## Retrieved Lessons
- **Valve-driven-tank-level-prediction**: Use fixed delta vectors based on valve and comparison case.
- **State-prediction-tk05-h18**: V1 (A/B) with HIGH comparison has delta `[-1, +1, 0, 0]`.
- **State-prediction-tk05-h06**: V1 (A/B) with LOW comparison has delta `[-1, 0, 0, 0]`.
- **State-prediction-tk05-h18**: V1 (A/B) with EQUAL comparison is untested but inferred to have delta `[0, 0, 0, 0]` based on missing data.

## Execution Checklist
1. **Identify the valve**: V1 (A/B).
2. **Compare A and B**: Both are 1 → **EQUAL**.
3. **Retrieve delta vector**: For V1 and EQUAL, use `[0, 0, 0, 0]` (inferred from missing data).
4. **Apply delta**:
   - A: 1 + 0 = 1
   - B: 1 + 0 = 1
   - C: 4 + 0 = 4
   - D: 7 + 0 = 7
5. **Clamp to zero**: All values are non-negative.

## Cautions
- **Unverified delta vectors**: For V1 and EQUAL, the delta is inferred and may not match actual rules.
- **Clamping**: Ensure all tank levels are non-negative after updates.
- **Comparison case**: Use original before-state tanks, not updated values.

Current observations and environment feedback always override this skill.