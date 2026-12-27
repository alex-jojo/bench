# Predict Tank Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a single valve based on comparison cases and fixed delta vectors.

## Possible Strategies
1. **Identify Valve**: Determine the active valve (V1: A/B, V2: B/C, V3: C/D).
2. **Compare Tanks**: Evaluate the comparison case (HIGH, EQUAL, LOW) for the valve's assigned tanks.
3. **Apply Delta Vector**: Use predefined rules to get the delta vector for the valve and comparison case.
4. **Update Tanks**: Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.
5. **Output Result**: Return the updated tank levels after processing the valve action.

## Retrieved Lessons
- **Valve V1 (A/B)**: For comparison case **LOW** (A < B), the delta vector is `[0, -1, 0, 0]` (B decreases by 1).
- **Valve V2 (B/C)**: For comparison case **LOW** (B < C), the delta vector is `[0, -1, +1, -1]` (B decreases by 1, C increases by 1, D decreases by 1).
- **Valve V3 (C/D)**: For comparison case **LOW** (C < D), the delta vector is `[0, 0, -1, +1]` (C decreases by 1, D increases by 1).

## Execution Checklist
1. **Identify Valve**: Confirm the specified valve is V1 (A/B).
2. **Compare Tanks**: Check A=3, B=7 → A < B → comparison case is **LOW**.
3. **Apply Delta Vector**: Use delta `[0, -1, 0, 0]` for V1 in LOW.
4. **Update Tanks**:
   - A: 3 + 0 = 3
   - B: 7 + (-1) = 6
   - C: 6 + 0 = 6
   - D: 4 + 0 = 4
5. **Clamp Negative Values**: All values are non-negative, so no changes needed.

## Cautions
- Assumes access to a rule table mapping valves to delta vectors.
- Requires accurate comparison case identification.
- If the comparison case is not explicitly covered in the rules, infer based on closest available patterns.
- Negative values are clamped to zero, not allowed to go below zero.