# Valve Action Prediction for Tank System TK10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels of four tanks [A, B, C, D] after opening a specified valve (V1, V2, or V3), based on initial levels and the comparison state of the connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A/B, V2: B/C, V3: C/D)
2. Evaluate the comparison state (HIGH, EQUAL, LOW) of the connected tanks
3. Apply valve-specific adjustment rules based on the comparison state
4. Clamp any negative tank levels to 0

## Retrieved Lessons
- **tank-comparison-level-adjustment**: Provides the foundation for evaluating tank comparisons and applying base adjustments.
- **state-prediction-tk10-h08**: Defines that when V3 is opened and the comparison is EQUAL, D decreases by 1.
- **state-prediction-tk10-h10**: Confirms that for V3 (C/D) EQUAL, D decreases by 1.

## Execution Checklist
1. **Identify Valve Connection**:
   - V3 connects tanks C and D.
2. **Compare Initial Levels**:
   - C = 4, D = 4 → Comparison is EQUAL.
3. **Apply Adjustment**:
   - For V3 and EQUAL comparison: D decreases by 1.
   - No changes to A, B, or C.
4. **Clamp Negative Levels**:
   - D = 4 - 1 = 3 (no clamping needed).
5. **Final Levels**:
   - A: 5, B: 8, C: 4, D: 3.

## Cautions
- Only the specified valve (V3) is active; other valves remain inactive.
- Adjustments are applied to all tanks simultaneously.
- Negative levels are clamped to 0, but this is not needed in this case.
- Ensure the adjustment rules match the specific valve and comparison state.

Current observations and environment feedback always override this skill.