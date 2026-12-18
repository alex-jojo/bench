# Valve Level Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve, applying standardized delta rules based on comparison cases between connected tanks.

## Possible Strategies
1. Confirm the valve identity (V3) and its connected tanks (C and D)
2. Evaluate the comparison case between C and D (HIGH, EQUAL, or LOW)
3. Retrieve the delta vector from the standardized rule table for V3 and HIGH comparison
4. Apply the delta vector to all four tanks simultaneously with clamping to zero

## Retrieved Lessons
- **Valve Delta Rules**: Use the standardized delta vectors from `valve-delta-rule-comparison-cases` for consistent application across all valves and comparison cases.
- **Delta Application**: Apply changes to all four tanks simultaneously using `max(0, before[i] + delta[i])`.
- **Comparison Logic**: For V3 (C-D), HIGH means C > D, which triggers a specific delta vector.

## Execution Checklist
1. **Identify Valve**: Confirm the action is V3 (connected to C and D).
2. **Determine Comparison**: Check C (7) > D (4) → HIGH.
3. **Retrieve Delta**: Use delta vector [0, -1, 0, -1] for V3 HIGH.
4. **Apply Delta**:
   - A: 2 + 0 = 2
   - B: 4 + (-1) = 3
   - C: 7 + 0 = 7
   - D: 4 + (-1) = 3
5. **Clamp Values**: All values are ≥0, no adjustments needed.

## Cautions
- Assumes the delta rules for V3 HIGH are correctly defined.
- Requires accurate determination of the comparison case between C and D.
- No clamping needed in this case, but always verify after applying deltas.

Current observations and environment feedback always override this skill.