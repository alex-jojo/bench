# Valve Low Delta V2 Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening valve V2 with a LOW comparison case between tanks B and C.

## Possible Strategies
1. Confirm valve action is V2 (connected to B and C)
2. Verify comparison case is LOW (B < C) using initial levels
3. Apply standardized delta vector for V2 LOW case
4. Calculate new levels with zero clamping

## Retrieved Lessons
- Use delta vector [-1, +1, 0, +1] for V2 LOW case (from valve-low-delta-v1-v2-v3)
- Apply delta to all four tanks simultaneously
- Clamp values to ≥0 after applying deltas

## Execution Checklist
1. Confirm valve action is V2
2. Verify B (1) < C (5) for LOW comparison
3. Apply delta [-1, +1, 0, +1] to [1, 1, 5, 4]:
   - A: 1 + (-1) = 0
   - B: 1 + 1 = 2
   - C: 5 + 0 = 5
   - D: 4 + 1 = 5
4. Confirm all values ≥0 (no clamping needed)

## Cautions
- Assumes delta vector exists for V2 LOW case
- Requires exact comparison_case matching
- Delta applies to all tanks even if not directly connected

Current observations and environment feedback always override this skill.