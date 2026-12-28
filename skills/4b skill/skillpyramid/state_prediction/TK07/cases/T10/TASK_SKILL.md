# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve (V1, V2, or V3) based on pre-defined delta vectors tied to valve-comparison rules.

## Possible Strategies
1. **Identify the Valve**: Determine which valve is specified in the action.
2. **Compare Assigned Tanks**: Use the current tank levels to determine the comparison case (HIGH, EQUAL, LOW) between the two tanks controlled by the valve.
3. **Retrieve Delta Vector**: Use the valve’s rules to get the delta vector for the comparison case.
4. **Apply Delta**: Update all four tanks using the delta vector: `next_state[i] = max(0, before[i] + delta[i])`.
5. **Clamp to Zero**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve Assignment Logic**: V1 affects A/B, V2 affects B/C, V3 affects C/D (from `valve-driven-tank-level-prediction`).
- **Delta Vector Lookup**: For V1 in LOW case, delta is `[0, -1, 0, 0]` (from `state-prediction-tk07-h11`, `state-prediction-tk07-h15`, and `state-prediction-tk07-h16`).
- **Clamping Rule**: All tank levels are clamped to zero if negative (from `valve-driven-tank-level-prediction`).

## Execution Checklist
1. **Identify Valve**: Confirm the specified valve (V1 in this case).
2. **Compare Tanks**: For V1, compare A (2) and B (4). Since A < B, the comparison case is LOW.
3. **Apply Delta**: Use delta `[0, -1, 0, 0]` for V1 in LOW case.
4. **Update Levels**:
   - A: max(0, 2 + 0) = 2
   - B: max(0, 4 + (-1)) = 3
   - C: max(0, 3 + 0) = 3
   - D: max(0, 6 + 0) = 6
5. **Output Result**: [2, 3, 3, 6]

## Cautions
- Ensure the comparison case is correctly determined between the assigned tanks for the valve.
- Verify delta vectors match the specified valve and comparison case.
- Clamp all tank levels to zero if negative, even if the delta vector suggests a negative change.
- This skill assumes the delta vector is correctly defined for the given valve and comparison case. If no rule exists for a comparison, the agent must rely on observed patterns or default to zero changes.