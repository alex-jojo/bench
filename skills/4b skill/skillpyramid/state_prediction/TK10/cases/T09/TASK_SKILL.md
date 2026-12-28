# Valve Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve (V1, V2, or V3) based on a comparison case (HIGH, EQUAL, or LOW) derived from the valve's assigned tanks.

## Possible Strategies
1. **Identify Valve and Comparison Case**: Determine the active valve and its assigned tanks (V1: A/B, V2: B/C, V3: C/D). Compare the before-state values of the assigned tanks to determine the comparison case.
2. **Retrieve Delta Vector**: Use predefined rules to fetch the delta vector for the valve and comparison case.
3. **Apply Delta Vector**: Update all four tanks simultaneously using the retrieved delta vector, clamping values to zero if negative.

## Retrieved Lessons
- **V2 (B/C) - HIGH (B > C)**: Delta vector `[1, -1, 0, -1]` (from state-prediction-tk10-h04).
- **Comparison Logic**: Use HIGH, EQUAL, or LOW based on the before-state values of the valve's assigned tanks.
- **Delta Application**: Apply the same delta vector to all four tanks, even if only two are directly connected to the valve.

## Execution Checklist
1. **Identify Valve**: Confirm the active valve (V2 in this case).
2. **Determine Comparison Case**: 
   - For V2 (B/C), compare B=7 and C=2. Since 7 > 2, the comparison case is HIGH.
3. **Retrieve Delta Vector**: 
   - For V2 and HIGH, the delta vector is `[1, -1, 0, -1]`.
4. **Apply Delta Vector**: 
   - A: 8 + 1 = 9
   - B: 7 - 1 = 6
   - C: 2 + 0 = 2
   - D: 0 - 1 = -1 → clamped to 0.
5. **Validate Result**: Ensure all tank levels are nonnegative.

## Cautions
- Delta vectors are strictly based on the provided rules (e.g., state-prediction-tk10-h04) and may not generalize to all scenarios.
- Comparison cases must be determined solely from the valve's assigned tanks.
- Clamp all tank levels to zero if negative after applying deltas.
- This skill assumes access to the rule table for delta vector lookup and correct comparison case determination.