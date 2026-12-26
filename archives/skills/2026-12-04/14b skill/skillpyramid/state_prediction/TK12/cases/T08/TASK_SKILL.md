# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3), based on the initial levels and the comparison state (HIGH, LOW, EQUAL) of the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tank pair (V1: A-B, V2: B-C, V3: C-D).
2. Determine the comparison state (HIGH, LOW, EQUAL) of the assigned tanks.
3. Apply the valve-specific delta rules for the observed comparison state.
4. Compute new levels with zero-clamping for negative values.

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison-states**: Valve behavior is determined by comparing assigned tanks and applying predefined changes based on the comparison result (HIGH, LOW, EQUAL).
- **state-prediction-tk12-h09**: For V1 (A-B comparison) in HIGH state, apply `[-1, 0, +1, -1]` (A-1, B unchanged, C+1, D-1).
- **state-prediction-tk12-h10**: Confirms V1 HIGH results in A-1, B same, C+1, D-1.
- **state-prediction-tk12-h07**: Additional rules for other valves but not directly relevant to this case.

## Execution Checklist
1. **Identify Valve Assignment**: V1 affects tanks A and B.
2. **Compare Assigned Tanks**: A (3) > B (1) → HIGH.
3. **Apply Delta Rules for V1-HIGH**: 
   - A: 3 - 1 = 2
   - B: 1 + 0 = 1
   - C: 7 + 1 = 8
   - D: 0 - 1 = -1 → Clamp to 0.
4. **Final Levels**: [2, 1, 8, 0].

## Cautions
- Only apply rules for tested comparison states (e.g., V1-HIGH is supported, but V1-EQUAL or V1-LOW are untested here).
- Ensure zero-clamping is applied to all tanks post-calculation.
- Avoid assumptions for untested valve-comparison combinations.

Current observations and environment feedback always override this skill.