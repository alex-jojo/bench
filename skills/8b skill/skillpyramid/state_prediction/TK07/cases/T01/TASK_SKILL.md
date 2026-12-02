# Valve Effects Based on Comparison States

## Purpose
Predicts tank levels after opening a valve (V2) by applying standardized comparison-based adjustments from shared logic when the comparison is HIGH.

## Possible Strategies
1. **Verify Valve Assignment**: Confirm V2 connects tanks B and C.
2. **Confirm Comparison**: Ensure the comparison (HIGH) matches B > C.
3. **Apply Adjustments**: Use fixed rules for V2 when B > C: B increases by 1, C decreases by 1.
4. **Clamp Levels**: Set any negative tank level to zero.

## Retrieved Lessons
- **valve-adjustment-based-on-comparison**: Defines V2 HIGH adjustments (B+1, C-1).
- **state-prediction-tk07-h04**: Ensures comparison-based prediction patterns are applied.
- **state-prediction-tk07-h07**: Validates valve activation level adjustments.

## Execution Checklist
1. **Check Comparison**: Confirm B (4) > C (1) for V2 HIGH.
2. **Apply Adjustments**: 
   - B = 4 + 1 = 5
   - C = 1 - 1 = 0
   - A and D remain unchanged.
3. **Clamp Levels**: Ensure all values ≥ 0.
4. **Output Result**: [6, 5, 0, 5]

## Cautions
- Assumes fixed adjustment rules for V2 HIGH (B+1, C-1).
- Zero-clamping is mandatory for all tanks.
- No changes to tanks not directly connected to V2.