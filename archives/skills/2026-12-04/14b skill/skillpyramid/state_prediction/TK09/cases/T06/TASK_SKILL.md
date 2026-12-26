# Valve State Prediction for TK09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks [A, B, C, D] after opening a specific valve (V1/V2/V3) based on initial levels and comparison state (LOW/EQUAL/HIGH).

## Possible Strategies
1. Identify valve connections: V1 (A-B), V2 (B-C), V3 (C-D)
2. Compare assigned tanks to determine comparison state
3. Apply predefined delta patterns from trajectory-specific rules
4. Clamp negative values to 0

## Retrieved Lessons
- **valve-comparison-effect-determination**: Establishes comparison-to-delta mapping with explicit clamping rules
- **state-prediction-tk09-h20**: Defines V2 LOW as [0, 0, 0, +1] (D increases by 1)
- **state-prediction-tk09-h13**: Confirms V2 HIGH applies B+1, C-1, D+1 (used as pattern reference)

## Execution Checklist
1. Validate input: [5, 2, 4, 5] with action V2
2. Compare B (2) and C (4) → LOW (B < C)
3. Apply V2 LOW delta from h20: [0, 0, 0, +1]
4. Calculate new levels:
   - A: 5 + 0 = 5
   - B: 2 + 0 = 2
   - C: 4 + 0 = 4
   - D: 5 + 1 = 6
5. Clamp results (no negatives in this case)

## Cautions
- Delta patterns vary per valve/comparison state
- Only use explicitly defined rules (e.g., h20's V2 LOW)
- Always verify comparison direction before applying deltas
- Negative clamping is required for all tanks

Current observations and environment feedback always override this skill.