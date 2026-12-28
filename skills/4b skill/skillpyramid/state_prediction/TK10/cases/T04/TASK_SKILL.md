# Valve Delta Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specific valve (V1, V2, or V3) based on pre-defined delta vectors tied to valve-comparison cases, using rules derived from trajectory-based evidence.

## Possible Strategies
1. **Identify Valve and Comparison Case**: Determine the active valve and its assigned tanks, then evaluate the comparison case (HIGH, EQUAL, or LOW) based on the before-state values of the assigned tanks.
2. **Retrieve Delta Vector**: Fetch the delta vector for the valve and comparison case from the relevant lower-level skill (e.g., state-prediction-tk10-h04).
3. **Apply Delta Vector**: Update all four tanks simultaneously using the retrieved delta vector, clamping values to zero if negative.
4. **Return Updated State**: Provide the final tank levels [A, B, C, D] after applying the delta vector.

## Retrieved Lessons
- **Valve-Delta Rule Inference (state-prediction-tk10-h04)**: For V1 (A/B) with LOW (A < B), delta vector is `[0, -1, 0, +1]`.
- **Consistency Check**: Apply delta vector to all four tanks simultaneously, even if only two are directly connected to the valve.
- **Clamping Rule**: If any tank level becomes negative after applying delta, set it to zero.

## Execution Checklist
1. **Validate Valve Identity**: Confirm the active valve is V1 (assigned to tanks A and B).
2. **Compute Comparison Case**: Compare A and B in the before-state. Since A=4 < B=6, the comparison case is LOW.
3. **Fetch Delta Vector**: Use the rule from state-prediction-tk10-h04 for V1 and LOW: `[0, -1, 0, +1]`.
4. **Apply Delta Vector**:
   - A: 4 + 0 = 4
   - B: 6 - 1 = 5
   - C: 7 + 0 = 7
   - D: 7 + 1 = 8
5. **Clamp Negative Values**: All values are non-negative, so no clamping is needed.
6. **Return Updated State**: [4, 5, 7, 8]

## Cautions
- Assumes consistent delta rules for the target valve. If inconsistent rules exist (e.g., conflicting deltas for V1 in HIGH case), use the most specific trajectory-based rule.
- Trajectory H04 shows that V1's LOW case delta `[0, -1, 0, +1]` aligns with the observed transition [4,6,7,7] → [4,5,7,8].
- If the environment reveals conflicting rules, prioritize the most recently observed trajectory evidence (e.g., H04 over H02 or H19).
- This skill does not resolve conflicts between lower-level skills; it abstracts delta application based on the provided rules.