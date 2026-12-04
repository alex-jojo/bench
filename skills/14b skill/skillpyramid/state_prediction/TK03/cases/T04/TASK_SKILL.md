# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks (A, B, C, D) after opening a specific valve (V1, V2, or V3), based on deterministic adjustment rules tied to the comparison state of the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the left and right tanks of the valve to determine the comparison state (HIGH, EQUAL, LOW)
3. Apply the predefined adjustment pattern for the valve and comparison state
4. Clamp any negative tank levels to zero

## Retrieved Lessons
- **valve-comparison-adjustment-pattern**: Provides a general framework for valve-driven adjustments based on tank comparisons.
- **state-prediction-tk03-h10**: Confirms V2's EQUAL and HIGH behavior (A/C decrease, D increases) but notes untested LOW case.
- **state-prediction-tk03-h18**: Defines V2's LOW adjustment as [-1, -1, +1, 0] (A-1, B-1, C+1, D=0) with clamping for B < 0.

## Execution Checklist
1. **Identify Valve Assignment**: For V2, compare tanks B (left) and C (right).
2. **Determine Comparison State**: Given "LOW" means B < C.
3. **Apply Adjustment Pattern**: 
   - A = A - 1
   - B = B - 1
   - C = C + 1
   - D = D + 0
4. **Clamp Negative Levels**: Ensure B ≥ 0 after adjustment.
5. **Calculate Final Levels**:
   - A: 8 - 1 = 7
   - B: 3 - 1 = 2 (≥ 0, no clamp)
   - C: 9 + 1 = 10
   - D: 9 + 0 = 9

## Cautions
- Adjustment patterns for V2's LOW state are inferred from limited evidence (trajectory H18).
- No observed behavior for V2's LOW state in other skills (e.g., h10, h19).
- Ensure clamping is applied if B would fall below zero.

Current observations and environment feedback always override this skill.