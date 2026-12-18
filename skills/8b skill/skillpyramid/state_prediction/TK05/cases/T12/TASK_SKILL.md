# Valve Action Tank Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve with a given comparison case using standardized delta rules.

## Possible Strategies
1. Confirm the specified valve (V1) and its connected tanks (A-B)
2. Evaluate the comparison_case between A and B (LOW)
3. Retrieve the delta vector for V1 LOW from the valve-delta-rule-comparison-cases
4. Apply the delta vector to all four tanks simultaneously with clamping

## Retrieved Lessons
- Use the delta vector [-1, 0, +1, 0] for V1 LOW comparison
- Apply deltas to all four tanks simultaneously
- Clamp results to ≥0

## Execution Checklist
1. Confirm valve is V1 (connected to A and B)
2. Verify comparison_case is LOW (A=4 < B=9)
3. Apply delta vector [-1, 0, +1, 0] to [4, 9, 8, 2]:
   - A: 4-1=3
   - B: 9+0=9
   - C: 8+1=9
   - D: 2+0=2
4. Confirm all values ≥0 (no clamping needed)

## Cautions
- Ensure correct valve identification (V1)
- Verify comparison_case calculation (A < B)
- Apply all deltas simultaneously to maintain consistency
- No other valves are active

Current observations and environment feedback always override this skill.