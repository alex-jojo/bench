# Valve Adjustment Prediction for TK02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A', B', C', D'] after opening a specified valve (V1, V2, or V3) based on the comparison state (LOW, EQUAL, HIGH) of its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison state (EQUAL in this case)
3. Apply valve-specific delta rules from observed patterns
4. Clamp any negative values to zero

## Retrieved Lessons
- From `valve-adjustment-based-on-tank-comparison`: General framework for valve adjustments based on tank comparisons
- From `state-prediction-tk02-h04`: V3 increases C by 1 when C == D (EQUAL)
- From `state-prediction-tk02-h06`: V3 increases C by 1 when C > D (HIGH)
- From `state-prediction-tk02-h02`: V3 has no defined rule for EQUAL but has rules for LOW and HIGH

## Execution Checklist
1. Confirm valve assignment: V3 → tanks C and D
2. Verify comparison state: C (9) == D (9) → EQUAL
3. Apply rule from `state-prediction-tk02-h04`: V3 with EQUAL → C increases by 1
4. Resulting levels: [A=2, B=8, C=10, D=9]
5. Clamp any negative values (none in this case)

## Cautions
- No direct evidence for V3's behavior when C == D in other trajectories
- Conflicting rules may exist for unresolved cases (e.g., EQUAL for V3)
- Always verify against current environment feedback if available

Current observations and environment feedback always override this skill.