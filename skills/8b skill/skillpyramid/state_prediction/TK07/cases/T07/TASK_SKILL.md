# Valve Effects Based on Tank Comparisons

## Purpose
Predicts tank levels after opening a valve (V1-V3) by applying standardized comparison-based adjustments from the shared valve adjustment logic.

## When to Use
- When a valve (V1, V2, or V3) is opened and its connected tanks' comparison state (HIGH/EQUAL/LOW) is known.
- For all comparison types across all valves.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

## Workflow
1. **Identify valve connections**: 
   - V1 connects A and B
   - V2 connects B and C
   - V3 connects C and D
2. **Compare connected tanks**: 
   - For V3, compare C and D (both 8, so EQUAL)
3. **Apply adjustments**:
   - **V3 (C & D) EQUAL**: C increases by 1, D decreases by 1
   - Resulting levels: A=8, B=7, C=9, D=7
4. **Clamp levels**: All values are non-negative, no clamping needed

## Verification
- Confirm the comparison result matches the valve's connected tanks (C=8, D=8 → EQUAL)
- Ensure all changes are applied simultaneously
- Validate no tank level is below zero

## Cautions
- Assumes standardized adjustment rules for all comparison cases
- Requires accurate initial comparison assessment
- Zero-clamping is enforced for all tanks