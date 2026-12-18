# Valve Delta Prediction for V1 HIGH

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening valve V1 with HIGH comparison by applying standardized delta rules from valve-delta-rules.

## Possible Strategies
1. Confirm valve V1 activation
2. Compare tanks A and B for HIGH status (A > B)
3. Retrieve delta vector [0, +1, 0, 0] from valve-delta-rules for V1 HIGH
4. Apply delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- **valve-delta-rules**: Defines delta vectors for V1 HIGH as [0, +1, 0, 0] (B↑1)
- **state-prediction-tk11-h15**: Confirms V1 HIGH delta application pattern

## Execution Checklist
1. Verify valve is V1 and comparison is HIGH (A > B)
2. Apply delta vector [0, +1, 0, 0] to all tanks:
   - A: before[0] + 0
   - B: before[1] + 1
   - C: before[2] + 0
   - D: before[3] + 0
3. Clamp all values to minimum 0
4. Output new levels [A', B', C', D']

## Cautions
- Ensure correct comparison determination between A and B
- Verify delta vector matches V1 HIGH case
- All tanks must receive the delta vector even if unrelated to the valve
- No other valves should influence the calculation

Current observations and environment feedback always override this skill.