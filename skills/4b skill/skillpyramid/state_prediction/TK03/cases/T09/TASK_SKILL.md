# Valve Delta Application Based on Comparison Cases

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison case between its assigned tanks.

## Possible Strategies
1. **Identify Valve**: Extract the valve (V1, V2, or V3) from the action parameter.
2. **Determine Comparison Case**: Compare the left and right tanks of the valve's assigned pair (e.g., B and C for V2).
3. **Retrieve Delta Vector**: Use the rule table to find the delta vector for the valve and comparison case (e.g., V2 with HIGH).
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector, clamping any negative values to zero.

## Retrieved Lessons
- **Valve V2 (B-C)** with **HIGH** comparison (B > C) uses delta vector `[0, 0, 0, +1]` (from state-prediction-tk03-h17 and state-prediction-tk03-h11).
- All deltas apply to all four tanks, even if only two are directly involved.
- Negative values are clamped to zero after applying the delta.

## Execution Checklist
1. **Identify Valve**: Confirm the valve is V2 (B-C pair).
2. **Compare Tanks**: Check B (9) and C (5). Since B > C, the comparison case is HIGH.
3. **Apply Delta Vector**: Use `[0, 0, 0, +1]` for V2 HIGH.
4. **Update Tanks**: 
   - A: max(0, 4 + 0) = 4
   - B: max(0, 9 + 0) = 9
   - C: max(0, 5 + 0) = 5
   - D: max(0, 7 + 1) = 8
5. **Output Result**: Final levels [4, 9, 5, 8].

## Cautions
- Exact delta values depend on the rule table, which is not explicitly provided in the context. Use the delta vector from the most relevant retrieved skill (e.g., state-prediction-tk03-h17).
- The problem's initial assumption that only assigned tanks are affected is contradicted by the example, where all tanks are updated.
- If the comparison case is untested (e.g., V2 LOW or V3 HIGH), the skill cannot generalize beyond the provided rules.