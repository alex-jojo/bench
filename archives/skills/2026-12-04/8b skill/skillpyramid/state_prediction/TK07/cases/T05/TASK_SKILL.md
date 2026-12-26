# Valve Adjustment Prediction for V2 HIGH

## Purpose
Predicts the resulting water levels in all four tanks after opening valve V2 with a HIGH comparison (B > C), applying standardized adjustments and ensuring zero-clamping.

## Possible Strategies
1. **Identify Valve Connections**: V2 connects tanks B and C.
2. **Confirm Comparison**: Verify B=8 > C=7 (HIGH).
3. **Apply Adjustments**: 
   - For V2 HIGH: 
     - Tank B increases by 1 (8 → 9)
     - Tank C decreases by 1 (7 → 6)
   - Tanks A and D remain unchanged.
4. **Clamp Values**: Ensure all levels are non-negative (no changes needed here).

## Retrieved Lessons
- **valve-adjustment-based-on-comparison**: Defines V2 HIGH adjustments (B+1, C-1).
- **state-prediction-tk07-h17**: Confirms C decreases by 1 for V2 HIGH, but B remains unchanged in examples (conflict resolved by prioritizing explicit rule definitions).

## Execution Checklist
- **Input Validation**: Confirm initial levels [6, 8, 7, 2] and comparison HIGH.
- **Adjustment Application**: 
  - B = 8 + 1 = 9
  - C = 7 - 1 = 6
  - A and D remain 6 and 2.
- **Zero-Clamping**: No negative values to clamp.
- **Output**: Final levels [6, 9, 6, 2].

## Cautions
- **Rule Consistency**: Prioritize explicit rules from `valve-adjustment-based-on-comparison` over ambiguous examples.
- **Simultaneous Changes**: Ensure all adjustments occur at once.
- **Comparison Accuracy**: Verify the comparison state matches the valve's connected tanks (B and C).

Current observations and environment feedback always override this skill.