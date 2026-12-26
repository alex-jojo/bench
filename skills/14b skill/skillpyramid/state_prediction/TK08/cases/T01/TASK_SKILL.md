# Valve Action Prediction for TK08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a single valve based on comparison cases and predefined delta vectors.

## Possible Strategies
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Determine comparison case (HIGH, LOW, EQUAL) from initial state
3. Apply delta vector from rule table for valve+case
4. Clamp negative values to zero

## Retrieved Lessons
- From state-prediction-tk08-h15: V3 LOW case uses delta [-1, 0, -1, +1] (C < D)
- From state-prediction-tk08-h09: Confirmed V3 LOW case affects A, C, D
- From state-prediction-tk08-h03: Delta application must be simultaneous across all tanks

## Execution Checklist
1. Confirm valve assignment (V3 = C-D)
2. Validate comparison case (C=6 < D=7 → LOW)
3. Apply delta [-1, 0, -1, +1] to [A,B,C,D]:
   - A: 6-1=5
   - B: 7+0=7
   - C: 6-1=5
   - D: 7+1=8
4. Clamp any negative values (none needed here)

## Cautions
- Only applies to single-valve operations
- Requires explicit rule tables for delta vectors
- Clamping may alter physical accuracy but is required per rules
- Unobserved cases (EQUAL, HIGH for V3) remain speculative

Current observations and environment feedback always override this skill.