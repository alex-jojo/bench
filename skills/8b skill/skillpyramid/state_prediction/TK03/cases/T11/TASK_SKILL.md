# Valve Level Prediction (TK03)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels [A, B, C, D] after opening a specified valve (V1/V2/V3) based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the valve (V3 in this case)
2. Compare connected tanks (C and D for V3)
3. Apply delta vector from rule table for EQUAL comparison case
4. Update all tanks simultaneously with zero-flooring

## Retrieved Lessons
- **Valve V3 EQUAL Case**: Delta vector [-1, 0, -1, 0] (from state-prediction-tk03-h19 example)
- **Comparison Logic**: For V3, compare C and D levels
- **Delta Application**: All tanks updated simultaneously with max(0, before + delta)

## Execution Checklist
1. **Valve Identification**: Confirm action is V3 (C-D connection)
2. **Comparison Case**: 
   - C = 7, D = 7 → EQUAL
3. **Delta Vector**: 
   - V3 EQUAL → [-1, 0, -1, 0]
4. **Apply Changes**:
   - A: max(0, 1 + (-1)) = 0
   - B: max(0, 9 + 0) = 9
   - C: max(0, 7 + (-1)) = 6
   - D: max(0, 7 + 0) = 7

## Cautions
- Ensure correct valve assignment (V3 affects C/D)
- Verify comparison_case calculation (EQUAL when C=D)
- Apply all deltas simultaneously
- Enforce zero-flooring for negative values

Current observations and environment feedback always override this skill.