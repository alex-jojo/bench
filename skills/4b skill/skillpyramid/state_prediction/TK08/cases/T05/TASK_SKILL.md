# Valve Comparison Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies fixed delta vectors to four tanks based on comparison between assigned tanks of a specified valve. Each valve's effect depends on the relationship (HIGH, EQUAL, LOW) between its controlled tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the left tank to the right tank (HIGH if left > right, EQUAL if equal, LOW if left < right).
3. Apply the fixed delta vector for the valve and comparison case to all four tanks.
4. Clamp tank levels to zero if negative.
5. Return updated levels [A, B, C, D].

## Retrieved Lessons
- **V3 (C/D) in HIGH case**: Delta vector `[-1, 0, 0, -1]` (from state-prediction-tk08-h10).
- **Clamping**: All tank levels are clamped to zero if negative.
- **Valve specificity**: Only the specified valve is active; others remain inactive.

## Execution Checklist
1. **Identify valve**: Confirm the specified valve is V3.
2. **Determine comparison case**: For V3, compare C (7) and D (4). Since C > D, the comparison is HIGH.
3. **Retrieve delta vector**: Use `[-1, 0, 0, -1]` for V3 in HIGH case (from state-prediction-tk08-h10).
4. **Apply delta to all tanks**:
   - A: 9 + (-1) = 8
   - B: 3 + 0 = 3
   - C: 7 + 0 = 7
   - D: 4 + (-1) = 3
5. **Clamp negative values**: All values are non-negative, so no changes needed.

## Cautions
- **Unverified rules**: Some comparison cases (e.g., V3 in HIGH) may not be fully tested in the trajectory.
- **Delta consistency**: Ensure the delta vector matches the provided rules for the valve and comparison case.
- **Environment feedback**: Current observations always override the skill's predictions.

Current observations and environment feedback always override this skill.