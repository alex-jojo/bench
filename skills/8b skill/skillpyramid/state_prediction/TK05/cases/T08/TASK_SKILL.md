# Valve Level Prediction (TK05)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on pre-defined delta rules for comparison cases (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve (V3) and its connected tanks (C and D)
2. Confirm the comparison case (LOW) between C and D
3. Retrieve the standardized delta vector for V3's LOW case: [0, -1, +1, +1]
4. Apply the delta to all four tanks simultaneously
5. Clamp any negative results to zero

## Retrieved Lessons
- **Valve Delta Rules**: Use the standardized delta vector from `valve-delta-rule-comparison-cases` for V3 LOW: [0, -1, +1, +1]
- **Simultaneous Updates**: Apply all four tank changes at once using `max(0, before[i] + delta[i])`
- **Comparison Logic**: Always evaluate the comparison between connected tanks (C vs D) before applying deltas

## Execution Checklist
- **Valve Identification**: Confirm action is V3 (connected to C and D)
- **Comparison Check**: Verify C (4) < D (5) = LOW
- **Delta Application**: 
  - A: 5 + 0 = 5
  - B: 4 + (-1) = 3
  - C: 4 + 1 = 5
  - D: 5 + 1 = 6
- **Clamping**: All values ≥0, no adjustments needed

## Cautions
- Ensure comparison is evaluated before valve activation
- Apply all deltas simultaneously to maintain consistency
- Verify delta vector matches the specified valve and comparison case
- Never apply partial updates or sequential changes

Current observations and environment feedback always override this skill.