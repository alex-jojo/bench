# Valve Operation Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1/V2/V3) with a known comparison case (LOW/EQUAL/HIGH) between its connected tanks.

## Possible Strategies
1. Identify the valve (V1/V2/V3) and comparison case (LOW/EQUAL/HIGH)
2. Retrieve the corresponding delta vector from the valve rules
3. Apply the delta vector to all four tanks simultaneously
4. Clamp all values to ≥0 using max(0, before[i] + delta[i])

## Retrieved Lessons
- **V1 LOW**: Δ = [0, -1, 0, +1] (from valve-delta-vectors-for-comparison-cases)
- **Clamping**: Ensure all values ≥0 using max(0, ...) (from state-prediction-tk08-h10)
- **Delta Application**: Apply full vector to all tanks, not just connected ones (from state-prediction-tk08-h12)

## Execution Checklist
1. **Valve Identification**: Confirm action is V1 (tanks A & B)
2. **Comparison Check**: Verify A < B (1 < 6) for LOW case
3. **Delta Application**: 
   - A: 1 + 0 = 1
   - B: 6 + (-1) = 5
   - C: 7 + 0 = 7
   - D: 10 + 1 = 11
4. **Clamping**: All values ≥0, no adjustments needed

## Cautions
- Only apply V1 LOW delta vector when A < B
- Full vector affects all tanks even if not directly connected
- No examples exist for V1 EQUAL/HIGH cases

Current observations and environment feedback always override this skill.