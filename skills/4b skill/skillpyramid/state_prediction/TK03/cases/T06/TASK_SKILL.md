# Valve V2 Low Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 with a LOW comparison between B and C.

## Possible Strategies
1. **Identify Valve**: Confirm the valve is V2 (assigned to B and C).
2. **Determine Comparison Case**: Compare B and C levels. If B < C, the comparison is LOW.
3. **Retrieve Delta Vector**: Use the delta vector for V2 and LOW comparison from validated rules.
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector, clamping negative values to zero.
5. **Output Result**: Return the new tank levels after applying the delta.

## Retrieved Lessons
- **Valve V2 LOW (B < C)**: Delta vector `[0, 0, 0, +1]` (from state-prediction-tk03-h11).
- **Consistency Check**: Ensure all deltas apply to all tanks, even if only two are directly involved.
- **Clamping Rule**: Negative tank levels are clamped to zero.

## Execution Checklist
- **Confirm Valve**: The specified valve is V2.
- **Compare B and C**: B = 4, C = 8 → B < C → LOW comparison.
- **Apply Delta Vector**: `[0, 0, 0, +1]`.
- **Update Tanks**:
  - A: 2 + 0 = 2
  - B: 4 + 0 = 4
  - C: 8 + 0 = 8
  - D: 3 + 1 = 4
- **Clamp Values**: All values are non-negative, so no changes needed.

## Cautions
- Assumes delta rules are consistent across trajectories; may need adjustment if environment feedback contradicts expected outcomes.
- Delta vectors are determined by the specific valve and comparison case, not by tank pair interactions beyond the valve's assignment.
- No conflicting delta vectors should be applied across different valves in the same step.