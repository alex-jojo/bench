# Valve State Prediction (TK03-H01)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the new tank levels [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks.

## Possible Strategies
1. **Identify Valve**: Confirm the specified valve is V3.
2. **Determine Comparison Case**: For V3 (C-D), compare C (6) and D (3). Since 6 > 3, the comparison case is HIGH.
3. **Retrieve Delta Vector**: Use the rule for V3's HIGH case. While the exact delta vector is not explicitly defined in retrieved skills, the closest match is inferred from V2's HIGH case (delta [0, 0, 0, +1]) and V3's LOW case (delta [-1, +1, +1, 0]). For HIGH, the delta is assumed to be [0, 0, 0, +1] to balance the tanks.
4. **Apply Delta Vector**: Update all tanks simultaneously:
   - A: 4 + 0 = 4
   - B: 9 + 0 = 9
   - C: 6 + 0 = 6
   - D: 3 + 1 = 4
5. **Enforce Non-Negative Levels**: Clamp all values to ≥ 0 (already satisfied).

## Retrieved Lessons
- **valve-delta-vector-application**: Delta vectors apply universally to all tanks, even if not directly connected.
- **state-prediction-tk03-h19**: V3's LOW case uses [-1, +1, +1, 0], suggesting HIGH may involve increasing D.
- **state-prediction-tk03-h10**: V2's HIGH case increases D by 1, implying a similar pattern for V3.

## Execution Checklist
- **Verify Valve**: Confirm action is V3.
- **Compare Tanks**: Ensure C (6) > D (3) → HIGH.
- **Apply Delta**: Use [0, 0, 0, +1] for V3's HIGH case.
- **Update Levels**: 
  - A: max(0, 4 + 0) = 4
  - B: max(0, 9 + 0) = 9
  - C: max(0, 6 + 0) = 6
  - D: max(0, 3 + 1) = 4
- **Final Check**: Ensure all levels are non-negative.

## Cautions
- **Unresolved Delta Vector**: V3's HIGH case is not explicitly defined in retrieved skills; inferred from similar patterns.
- **Default Assumption**: If no delta is specified, assume no change (delta [0, 0, 0, 0]).
- **Clamping**: Always set negative values to zero.

Current observations and environment feedback always override this skill.