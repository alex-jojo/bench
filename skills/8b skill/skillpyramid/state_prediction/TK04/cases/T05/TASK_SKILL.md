# Valve Level Prediction (TK04)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on comparison cases and fixed delta rules.

## Possible Strategies
1. Identify the valve (V1/V2/V3) and its connected tanks
2. Compare the connected tanks to determine the comparison case (HIGH/EQUAL/LOW)
3. Retrieve the delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- **Valve V1 (A-B) HIGH case**: Delta = [+1, 0, -1, +1] (from state-prediction-tk04-h06 and h16)
- **All deltas apply simultaneously to all tanks**
- **Negative levels must be clamped to zero**

## Execution Checklist
1. **Valve Identification**: Confirm action is V1 (A-B connection)
2. **Comparison Case**: Verify A (9) > B (4) = HIGH
3. **Delta Vector**: Use [+1, 0, -1, +1] for V1 HIGH
4. **Simultaneous Updates**:
   - A: 9 + 1 = 10
   - B: 4 + 0 = 4
   - C: 0 + (-1) = -1 → clamp to 0
   - D: 9 + 1 = 10
5. **Final Levels**: [10, 4, 0, 10]

## Cautions
- Ensure delta vectors are applied simultaneously to all tanks
- Clamp all negative values to zero
- Verify comparison case matches the valve's connected tanks
- This skill assumes the delta rules from state-prediction-tk04-h06 and h16 are valid for the given comparison case

Current observations and environment feedback always override this skill.