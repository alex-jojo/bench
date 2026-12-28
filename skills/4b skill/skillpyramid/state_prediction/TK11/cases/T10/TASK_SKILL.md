# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specific valve based on comparison cases and fixed delta vectors.

## Possible Strategies
1. **Identify Valve**: Determine which valve is active (V1: A/B, V2: B/C, V3: C/D).
2. **Determine Comparison Case**: Evaluate the relationship between the assigned tanks (EQUAL, HIGH, LOW).
3. **Apply Delta Vector**: Use lower-level skills to retrieve the delta vector for the valve and comparison case.
4. **Update Tanks**: Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve V2 (B/C) in HIGH case**: Delta vector [0, 0, 0, -1] (from state-prediction-tk11-h07 and h18).
- **Clamping**: All updates are applied simultaneously, with tank levels clamped to zero if negative.

## Execution Checklist
1. **Identify Valve**: Confirm the active valve is V2 (B/C).
2. **Compare Assigned Tanks**: B=8, C=5 → B > C → HIGH.
3. **Retrieve Delta Vector**: For V2 HIGH, delta = [0, 0, 0, -1].
4. **Apply Delta**: 
   - A: 4 + 0 = 4
   - B: 8 + 0 = 8
   - C: 5 + 0 = 5
   - D: 4 + (-1) = 3
5. **Clamp Values**: All values are non-negative, so no clamping needed.

## Cautions
- Ensure correct comparison case mapping and delta vector retrieval.
- Delta vectors may affect unassigned tanks (e.g., D for V2), as per the problem's rules.
- Always verify that the delta vector aligns with the valve's assigned tanks and comparison case.