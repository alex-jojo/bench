# Valve Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in [A, B, C, D] order after opening a specified valve (V1, V2, or V3) based on predefined delta rules for comparison cases (HIGH/EQUAL/LOW).

## Possible Strategies
1. Identify the target valve (V1 in this case)
2. Compare the connected tanks (A vs B for V1)
3. Retrieve the delta vector from the valve-delta-rule-comparison-cases skill
4. Apply the delta to all four tanks simultaneously with zero-bound constraint

## Retrieved Lessons
- The delta vector for V1 with EQUAL comparison is [-1, 0, 0, 0] (from valve-delta-rule-comparison-cases)
- All four tanks receive simultaneous updates regardless of valve connectivity
- Levels are clamped to ≥0 after updates

## Execution Checklist
1. **Identify Valve**: Confirm action is V1 (connected to A and B)
2. **Determine Comparison**: Compare A (1) and B (1) → EQUAL
3. **Retrieve Delta**: Use [-1, 0, 0, 0] for V1 EQUAL case
4. **Apply Delta**:
   - A: max(0, 1 + (-1)) = 0
   - B: max(0, 1 + 0) = 1
   - C: max(0, 4 + 0) = 4
   - D: max(0, 7 + 0) = 7

## Cautions
- Ensure delta vectors apply to all four tanks, not just connected ones
- Verify zero-bound constraint for all tanks
- This calculation assumes the provided delta vector is correct for the EQUAL case

Current observations and environment feedback always override this skill.