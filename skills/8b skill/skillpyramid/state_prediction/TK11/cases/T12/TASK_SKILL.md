# Predict Tank Levels After Opening Valve V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening valve V3 with a HIGH comparison case.

## Possible Strategies
1. Confirm the specified valve is V3, which connects tanks C and D.
2. Evaluate the comparison case between C and D. Since the comparison is HIGH, tank C's level exceeds tank D's.
3. Retrieve the delta vector for V3 and HIGH comparison from the valve-delta-rules skill: `[0, -1, -1, 0]`.
4. Apply the delta vector to all four tanks simultaneously, clamping any negative values to zero.

## Retrieved Lessons
- **Valve Delta Rules**: For V3 HIGH, the delta vector is `[0, -1, -1, 0]` (B↓1, C↓1).
- **Clamping Mechanism**: Ensure no tank level falls below zero after applying deltas.

## Execution Checklist
- **Identify Valve**: Confirm action is V3 (connected to C and D).
- **Determine Comparison**: Verify C (10) > D (7) = HIGH.
- **Fetch Delta Vector**: Use `[0, -1, -1, 0]` for V3 HIGH.
- **Apply Deltas**: 
  - A: 9 + 0 = 9
  - B: 0 + (-1) = -1 → clamped to 0
  - C: 10 + (-1) = 9
  - D: 7 + 0 = 7
- **Output Result**: Final levels [9, 0, 9, 7].

## Cautions
- Assumes delta rules are correctly applied and clamping is enforced.
- Requires exact comparison case matching (HIGH/LOW/EQUAL) for accurate delta retrieval.
Current observations and environment feedback always override this skill.