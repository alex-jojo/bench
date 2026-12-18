# Predict Tank Levels After Opening V1 with LOW Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks (A, B, C, D) after opening valve V1 with a LOW comparison case between tanks A and B.

## Possible Strategies
1. Confirm valve action is V1
2. Verify comparison_case is LOW between A and B tanks
3. Retrieve delta vector for V1-LOW from rule table
4. Apply delta to all four tanks with clamping

## Retrieved Lessons
- **Valve V1 (A ↔ B) LOW comparison**: Delta vector is [-1, 0, 0, 0] (from state-prediction-tk06-h15)
- **Delta application**: Use shared operation to apply vector to all tanks simultaneously (apply-delta-vector-based-on-comparison)
- **Clamping**: Ensure no tank level drops below zero

## Execution Checklist
- **Valve Identification**: Confirm action is V1
- **Comparison Case**: Check A (6) < B (7) → LOW
- **Delta Vector**: Use [-1, 0, 0, 0] for V1-LOW
- **Apply Changes**:
  - A: 6 + (-1) = 5
  - B: 7 + 0 = 7
  - C: 3 + 0 = 3
  - D: 1 + 0 = 1
- **Clamping Check**: All values ≥ 0

## Cautions
- Ensure delta vector applies to all tanks even when valve only affects two
- Verify comparison is between correct tanks (A and B for V1)
- Double-check delta vector matches rule table for V1-LOW

Current observations and environment feedback always override this skill.