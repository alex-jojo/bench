# Valve V2 Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 based on the comparison of tanks B and C. The effect is determined by the comparison result (HIGH, EQUAL, or LOW) and applied as fixed deltas to all tanks.

## Possible Strategies
1. **Evaluate the comparison** between tanks B and C to determine if it is HIGH (B > C), EQUAL (B = C), or LOW (B < C).
2. **Apply the corresponding delta** for V2 based on the comparison result:
   - **HIGH (B > C):** A increases by 1, B decreases by 1, C remains unchanged, D decreases by 1.
   - **EQUAL (B = C):** No changes to any tanks.
   - **LOW (B < C):** A decreases by 1, B increases by 1, C increases by 1, D remains unchanged.
3. **Clamp all tank levels** to zero if any result is negative.

## Retrieved Lessons
- **Valve V2 effects** are determined by the comparison of tanks B and C (HIGH, EQUAL, or LOW), with fixed delta changes applied to all four tanks.
- **HIGH comparison** (B > C) triggers specific changes: A+1, B-1, D-1 (C remains unchanged).
- **Clamping** is required to ensure tank levels remain non-negative.

## Execution Checklist
1. **Compare B and C**:
   - B = 9, C = 3 → HIGH.
2. **Apply V2 HIGH delta**:
   - A: 8 + 1 = 9
   - B: 9 - 1 = 8
   - C: 3 (unchanged)
   - D: 4 - 1 = 3
3. **Verify non-negative values**:
   - All values are ≥ 0, so no clamping is needed.

## Cautions
- Assumes the comparison logic (HIGH, EQUAL, LOW) is accurately determined.
- If the comparison result is not HIGH, EQUAL, or LOW (e.g., due to invalid input), the skill may fail.
- The delta rules are derived from observed trajectories and may not cover all edge cases.

Current observations and environment feedback always override this skill.