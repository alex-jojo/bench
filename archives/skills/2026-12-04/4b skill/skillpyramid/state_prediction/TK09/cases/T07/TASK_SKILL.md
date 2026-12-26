# Valve Effect Prediction for Tank 09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a valve based on pre-valve tank comparisons and fixed valve effects.

## Possible Strategies
1. **Compare tanks assigned to the valve**: For V2, compare B and C.
2. **Apply valve-specific effect based on comparison result**:
   - If **B = C (EQUAL)**: C increases by 1.
3. **Calculate new tank levels**:
   - A and B remain unchanged.
   - C increases by 1.
   - D remains unchanged.
4. **Clamp values to zero** if any tank level becomes negative.

## Retrieved Lessons
- **Valve V2 (B & C)**: When B = C (EQUAL), C increases by 1 (confirmed in multiple trajectory examples).
- **Valve activation logic**: Only the specified valve affects tanks, with changes applied simultaneously.
- **Clamping negative values**: If any tank level drops below zero, set it to zero.

## Execution Checklist
- **Compare B and C**: Check if they are equal (EQUAL).
- **Apply V2 effect**: If EQUAL, increment C by 1.
- **Update all tanks**:
  - A: unchanged
  - B: unchanged
  - C: +1
  - D: unchanged
- **Verify non-negative values**: Ensure all tanks are ≥ 0.

## Cautions
- Ensure correct tank pairing for valve effects (V2 affects B and C).
- Verify comparison logic before applying changes.
- No cross-valve interactions are considered in this skill.
- If the comparison result is not EQUAL, use the corresponding rule from retrieved skills (e.g., HIGH or LOW).