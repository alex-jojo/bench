# Valve Effect Prediction for V3 with LOW Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening valve V3 when the C/D comparison is LOW.

## Possible Strategies
1. **Identify Comparison**: Confirm the comparison between tanks C and D (C < D for LOW).
2. **Apply V3 Effect**: Use the pre-defined effect for V3 when comparison is LOW (C increases by 1, D decreases by 1).
3. **Compute New Levels**: Adjust tanks C and D simultaneously, then clamp to zero if necessary.

## Retrieved Lessons
- **Valve Effect Determination**: V3's effect for LOW comparison is C+1, D-1 (from `valve-effect-determination-based-on-tank-comparison`).

## Execution Checklist
- **Check Comparison**: Verify C (2) < D (3) → LOW.
- **Apply Changes**: 
  - C: 2 → 3 (C+1)
  - D: 3 → 2 (D-1)
- **Validate**: No tank levels below zero. Final levels: [8, 2, 3, 2].

## Cautions
- Assumes pre-defined valve effects are correctly mapped to comparison outcomes.
- Only applies to V3's C/D comparison; other valves or comparisons require separate logic.
- If tanks were zero, clamping would override changes (e.g., D=0 → D remains 0 after decrement).

Current observations and environment feedback always override this skill.