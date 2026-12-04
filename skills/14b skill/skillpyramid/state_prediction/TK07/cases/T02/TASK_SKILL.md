# Valve State Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A-D after opening valve V3, based on the comparison state (HIGH/EQUAL/LOW) between tanks C and D.

## Possible Strategies
Evaluate the comparison state between tanks C and D using the valve-comparison-state-evaluator. Apply the pre-defined level changes for V3 based on the comparison state, and clamp any negative values to zero.

## Retrieved Lessons
- **state-prediction-tk07-h11**: Applies tank level changes for V3 based on comparison states. For V3 HIGH, the changes are: A increases by 1, B decreases by 1, C increases by 1.
- **valve-comparison-state-evaluator**: Evaluates relative tank states for valve actions. For V3, compares C (left) and D (right).
- **state-prediction-tk07-h05**: Notes that V3's HIGH state has specific level changes, though anomalies may exist in untested cases.

## Execution Checklist
1. **Evaluate Comparison State**: Use the valve-comparison-state-evaluator to confirm the comparison state for V3 (C vs D). In this case, the comparison is HIGH (C=8 > D=7).
2. **Apply V3's HIGH-Specific Changes**:
   - A increases by 1 (5 → 6)
   - B decreases by 1 (0 → -1, clamped to 0)
   - C increases by 1 (8 → 9)
   - D remains unchanged (7)
3. **Clamp Negative Values**: Ensure no tank level drops below zero. B is clamped from -1 to 0.
4. **Return Updated Levels**: Final levels are [6, 0, 9, 7].

## Cautions
- The rules for V3's HIGH state are based on retrieved skills and may not align with all possible scenarios.
- Only the specified valve (V3) is activated; other valves remain inactive.
- Untested scenarios (e.g., V3 with C = D or C < D) may require additional validation.

Current observations and environment feedback always override this skill.