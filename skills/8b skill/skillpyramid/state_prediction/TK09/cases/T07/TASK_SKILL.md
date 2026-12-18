# Valve Delta Prediction Based on Comparison Cases

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in [A, B, C, D] order after opening a specified valve (V1, V2, or V3) with a known comparison case (HIGH, EQUAL, LOW) between its connected tanks.

## Possible Strategies
1. **Identify the valve** (V1, V2, or V3) and its connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. **Determine the comparison case** between the connected tanks based on the initial levels:
   - HIGH: Left tank > Right tank
   - EQUAL: Left tank = Right tank
   - LOW: Left tank < Right tank
3. **Retrieve the delta vector** for the valve-comparison pair from the rule table:
   - V1 (A-B): 
     - HIGH: `[0, -1, +1, +1]`
     - EQUAL: `[0, 0, 0, 0]`
     - LOW: `[0, +1, -1, -1]`
   - V2 (B-C): 
     - HIGH: `[0, +1, -1, 0]`
     - EQUAL: `[0, 0, 0, 0]`
     - LOW: `[0, -1, +1, 0]`
   - V3 (C-D): 
     - HIGH: `[0, 0, +1, -1]`
     - EQUAL: `[0, 0, 0, 0]`
     - LOW: `[0, 0, -1, +1]`
4. **Apply the delta vector** to all four tanks simultaneously using `next_state[i] = max(0, before[i] + delta[i])`.

## Retrieved Lessons
- **Valve Delta Rules**: Derived from observed patterns in `state-prediction-tk09-h09`, `state-prediction-tk09-h14`, and `state-prediction-tk09-h20`. These rules define fixed delta vectors for each valve-comparison pair.
- **Clamping Rule**: All tank levels must be set to 0 if negative after applying deltas.
- **Simultaneous Updates**: Deltas are applied to all tanks at once, even if the valve only connects two tanks.

## Execution Checklist
1. **Validate Valve and Comparison**: Confirm the specified valve (V2) and comparison case (EQUAL) match the initial levels.
2. **Fetch Delta Vector**: For V2 and EQUAL, use `[0, 0, 0, 0]` as the delta vector.
3. **Apply Deltas**: 
   - A: `4 + 0 = 4`
   - B: `9 + 0 = 9`
   - C: `9 + 0 = 9`
   - D: `6 + 0 = 6`
4. **Clamp Values**: All values are non-negative, so no changes are needed.
5. **Output Result**: Final levels are `[4, 9, 9, 6]`.

## Cautions
- **Unresolved Cases**: Rules for certain valve-comparison pairs (e.g., V1 LOW, V3 HIGH) are not fully validated but follow consistent patterns.
- **Clamping Rule**: Always ensure values are ≥0 after applying deltas.
- **Fixed Deltas**: Use only the delta vectors defined in the rule table; do not extrapolate for untested cases.

Current observations and environment feedback always override this skill.