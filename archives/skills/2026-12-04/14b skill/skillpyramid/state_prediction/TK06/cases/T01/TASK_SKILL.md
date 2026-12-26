# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after a single valve operation based on comparison states (HIGH, EQUAL, LOW) of connected tanks.

## Possible Strategies
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Compare connected tanks to determine state (HIGH, EQUAL, LOW)
3. Apply valve-specific delta rules from observed trajectories
4. Clamp negative values to zero

## Retrieved Lessons
- From **state-prediction-tk06-h04**: When V2 is opened and B > C (HIGH), increase C by 1 and decrease D by 1
- From **valve-driven-state-prediction-pattern**: Changes apply simultaneously to all tanks, with negative levels clamped to zero
- From **state-prediction-tk06-h08**: Confirmed V2 HIGH case increases C by 1 and decreases D by 1 while leaving A and B unchanged

## Execution Checklist
1. Validate input: [A, B, C, D] = [8, 7, 6, 7], action = V2
2. Compare B (7) and C (6) → HIGH (B > C)
3. Apply V2 HIGH rule:
   - C = 6 + 1 = 7
   - D = 7 - 1 = 6
   - A and B remain unchanged
4. Clamp values: All results (8, 7, 7, 6) are non-negative

## Cautions
- Only applies to single valve operations
- Does not account for sequential valve actions or external inflows
- Untested cases (e.g., V2 EQUAL) require additional validation

Current observations and environment feedback always override this skill.