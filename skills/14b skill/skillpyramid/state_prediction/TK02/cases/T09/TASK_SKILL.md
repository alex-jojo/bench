# Valve Adjustment Prediction for TK02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on the comparison state (LOW, EQUAL, HIGH) between the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the assigned tanks to determine the state (LOW, EQUAL, HIGH)
3. Apply the predefined adjustment pattern for the valve-state combination
4. Enforce non-negative constraints (set negative levels to 0)

## Retrieved Lessons
- From **state-prediction-tk02-h16**: When V3 is opened and C is LOW compared to D, A and C both decrease by 1 (e.g., [2,8,6,11] → [1,8,6,11])
- From **state-prediction-tk02-h04**: V3 affects C directly based on comparison (LOW: decrease C by 1, EQUAL: increase C by 1)
- From **valve-adjustment-based-on-tank-comparison**: Only the specified valve opens, and changes happen simultaneously across all tanks

## Execution Checklist
1. Confirm the valve to open (V3 in this case)
2. Compare C (1) and D (2) → LOW (C < D)
3. Apply the V3-LOW rule: 
   - Decrease A by 1 (8 → 7)
   - Decrease C by 1 (1 → 0)
   - Leave B (6) and D (2) unchanged
4. Enforce zero-flooring: C becomes 0 (already non-negative)
5. Final levels: [7, 6, 0, 2]

## Cautions
- Adjustment patterns are valve-state specific but not explicitly provided in context; rely on inferred patterns from historical data
- Zero-flooring must be explicitly applied to prevent negative levels
- No evidence exists for EQUAL or HIGH comparisons for V3; assume only LOW adjustments are defined

Current observations and environment feedback always override this skill.