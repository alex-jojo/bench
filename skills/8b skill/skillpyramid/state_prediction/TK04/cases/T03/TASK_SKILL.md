# Valve State Update Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve with a given comparison case between its connected tanks.

## Possible Strategies
1. Identify the valve (V1/V2/V3) and its connected tanks
2. Compare the left tank to the right tank to determine the comparison case (HIGH/EQUAL/LOW)
3. Retrieve the fixed delta vector for the valve and comparison case from the rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- **Valve V3 (C-D connection)** has a delta vector of `[0, -1, 0, +1]` for HIGH comparison cases (C > D)
- **Comparison case determination** is based on the left tank (C) vs. right tank (D) for V3
- **Delta vectors apply to all four tanks** simultaneously, even if not directly connected
- **Clamp values to zero** if any tank level becomes negative after applying deltas

## Execution Checklist
1. **Identify Valve**: Confirm action is V3 (connected to C and D)
2. **Determine Comparison Case**: 
   - Compare C (6) and D (3) from before state [2, 3, 6, 3]
   - Since 6 > 3, comparison_case is HIGH
3. **Retrieve Delta Vector**: 
   - For V3 HIGH, delta = [0, -1, 0, +1] (from state-prediction-tk04-h06 and h20)
4. **Apply Deltas**:
   - A: 2 + 0 = 2
   - B: 3 + (-1) = 2
   - C: 6 + 0 = 6
   - D: 3 + 1 = 4
5. **Clamp Levels**: All values are non-negative, no clamping needed

## Cautions
- Assumes the delta vector for V3 HIGH is [0, -1, 0, +1] as defined in retrieved skills
- Requires correct identification of comparison_case (HIGH in this case)
- All four tanks must be updated simultaneously with the same delta vector
- No other valves are active, so no additional deltas apply

Current observations and environment feedback always override this skill.