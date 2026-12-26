# Valve V3 HIGH Comparison Adjustment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening valve V3 when the comparison between tanks C and D is HIGH (C > D) using standardized adjustment rules.

## Possible Strategies
1. **Identify connected tanks**: V3 connects tanks C and D.
2. **Confirm comparison**: Verify C (8) > D (7) matches the HIGH condition.
3. **Apply adjustment rules**: 
   - **C increases by 1** (8 → 9)
   - **D decreases by 1** (7 → 6)
4. **Clamp values**: Ensure no tank level is below zero.
5. **Return updated levels**: Output [A, B, C, D] after adjustments.

## Retrieved Lessons
- **valve-adjustment-based-on-comparison**: 
  - V3 HIGH (C > D) → D decreases by 1, C increases by 1.
  - All changes apply simultaneously; zero-clamping is enforced.

## Execution Checklist
- **Input Validation**: 
  - Confirm tanks C (8) and D (7) have HIGH comparison (C > D).
- **Adjustment Application**: 
  - Increase C by 1: 8 + 1 = 9
  - Decrease D by 1: 7 - 1 = 6
- **Final Clamping**: 
  - All values are non-negative; no clamping needed.
- **Output**: 
  - Resulting levels: [5, 0, 9, 6]

## Cautions
- **Assumption**: Adjustment rules for V3 HIGH are fixed and apply directly.
- **Simultaneity**: Ensure all changes (C and D) occur at once.
- **Unresolved Cases**: No untested comparisons for V3 HIGH in this scenario.