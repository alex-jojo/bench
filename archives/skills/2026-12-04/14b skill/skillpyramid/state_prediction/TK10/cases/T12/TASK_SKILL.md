# Valve Action Prediction for TK10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of all four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3), based on the comparison state (HIGH, EQUAL, LOW) of the valve's assigned tanks and predefined adjustment rules.

## Possible Strategies
1. Identify the valve's assigned tanks:
   - V1: A and B
   - V2: B and C
   - V3: C and D
2. Compare the levels of the assigned tanks to determine the comparison state (HIGH, EQUAL, LOW).
3. Apply the valve-specific adjustment pattern for the identified comparison state.
4. Clamp any negative tank levels to zero.

## Retrieved Lessons
- **tank-comparison-level-adjustment**: Provides the foundation for evaluating comparisons and applying base adjustments. This skill ensures the comparison state is correctly determined and that adjustments are applied consistently.
- **state-prediction-tk10-h10**: Demonstrates that for V3 and EQUAL comparison, the adjustment is D decreases by 1. This rule is consistent with the observed behavior in trajectory H10.
- **state-prediction-tk10-h04**: Shows that in some cases, adjustments to A and B may occur alongside D, but for this task, the H10 rule takes precedence as it aligns with the provided comparison state and valve action.

## Execution Checklist
1. **Identify Valve Assignment**:
   - V3 connects tanks C and D.
2. **Compare Levels**:
   - Before opening V3, tanks C and D have levels [2, 2], resulting in a comparison state of EQUAL.
3. **Apply Adjustment**:
   - For V3 and EQUAL, D decreases by 1 (per state-prediction-tk10-h10).
4. **Clamp Levels**:
   - Ensure no tank level falls below zero. In this case, D becomes 1, which is valid.
5. **Final Levels**:
   - A remains 9, B remains 1, C remains 2, D becomes 1.

## Cautions
- Valve-specific adjustment rules are task-specific and must be derived from the provided context, not assumed.
- Negative levels must be explicitly clamped to zero.
- Conflicting adjustment rules from different trajectories (e.g., h04 vs. h10) should be resolved by prioritizing the rule that aligns with the provided comparison state and the highest relevance score.

Current observations and environment feedback always override this skill.