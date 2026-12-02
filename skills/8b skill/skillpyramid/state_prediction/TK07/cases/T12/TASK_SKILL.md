# Valve Adjustment Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison state of its connected tanks. Applies standardized adjustments for the given comparison type.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the opened valve (V1: A & B, V2: B & C, V3: C & D).
2. **Validate Comparison**: Confirm the comparison state (HIGH, EQUAL, LOW) between the connected tanks using the initial levels.
3. **Apply Adjustment Rules**: Use the predefined adjustments for the valve and comparison type:
   - **V3 (C & D) with EQUAL**: 
     - Tank C increases by 1
     - Tank D decreases by 1
4. **Clamp Values**: Ensure all tank levels are non-negative (set to 0 if negative).

## Retrieved Lessons
- **Valve Adjustment Logic**: From `valve-adjustment-based-on-comparison`, V3's EQUAL comparison directly adjusts C and D.
- **Comparison Validation**: From `state-prediction-tk07-h17`, EQUAL comparisons for V3 require C and D to be equal before adjustment.
- **Zero-Clamping**: From `state-prediction-tk07-h07`, all levels must be clamped to zero if negative.

## Execution Checklist
- **Input Verification**: Confirm initial levels [9, 5, 7, 7] and valve V3.
- **Comparison Check**: C (7) and D (7) are equal → EQUAL.
- **Adjustment Application**:
  - C = 7 + 1 = 8
  - D = 7 - 1 = 6
  - A and B remain unchanged (9, 5).
- **Final Validation**: Clamp all values (no negatives here).

## Cautions
- Assumes the EQUAL comparison for V3 strictly follows the rule of increasing C and decreasing D.
- No other tanks are affected beyond the specified adjustments.
- Zero-clamping is enforced even if not needed in this case.

Current observations and environment feedback always override this skill.