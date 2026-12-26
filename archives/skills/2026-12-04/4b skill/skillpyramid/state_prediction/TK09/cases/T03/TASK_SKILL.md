# Predict Tank Levels After V2 Activation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in tanks A, B, C, and D after activating valve V2, given the initial levels and the comparison result between tanks B and C.

## Possible Strategies
1. Identify the valve's assigned tanks (B and C for V2)
2. Determine the pre-activation comparison result (LOW, EQUAL, or HIGH)
3. Apply the fixed delta changes based on the comparison
4. Clamp any negative values to zero

## Retrieved Lessons
- When B < C (LOW), V2 causes C to increase by 1 (from state-prediction-tk09-h04)
- Valves only affect their assigned tanks (B and C for V2)
- All changes occur simultaneously, and negative values are clamped to zero

## Execution Checklist
1. **Verify comparison**: Confirm B (3) < C (5) → LOW
2. **Apply V2 effect**: 
   - B remains unchanged (3)
   - C increases by 1 → 5 → 6
   - D remains unchanged (8)
3. **Clamp values**: All values are non-negative, so no changes needed
4. **Output final levels**: [A=1, B=3, C=6, D=8]

## Cautions
- Ensure comparison is between correct tanks (B vs C for V2)
- Verify delta application to all four tanks (only B and C are affected by V2)
- Handle zero clamping if any tank level becomes negative
- This solution assumes the consistent rule that V2 only affects B and C when B < C