# Valve Action Prediction for TK10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for valve V3 action in instance TK10 when C and D are EQUAL

## Possible Strategies
Apply valve-specific delta rules based on tank comparisons using TK10-specific rule patterns observed in trajectories H01 and H14

## Retrieved Lessons
- From *valve-comparison-delta-framework*: Core logic for delta application requires identifying valve, determining comparison case, retrieving delta vector, and applying changes atomically
- From *state-prediction-tk10-h01*: Confirmed that V3 EQUAL applies delta [+1, +1, 0, -1] to tanks A, B, C, D
- From *state-prediction-tk10-h14*: Supports comparison-based delta patterns for V3 when C=D

## Execution Checklist
1. Confirm valve V3 is assigned to tanks C and D
2. Verify initial levels [9, 1, 2, 2] show C=2 and D=2 (EQUAL)
3. Retrieve delta vector for V3 EQUAL case: [+1, +1, 0, -1]
4. Apply delta to all tanks:
   - A: 9 + 1 = 10
   - B: 1 + 1 = 2
   - C: 2 + 0 = 2
   - D: 2 - 1 = 1
5. Clamp any negative values to 0 (not needed here)

## Cautions
- Only applies to EQUAL comparison case for V3 in instance TK10
- Requires explicit rule table for other valves/comparison cases
- Assumes no cross-instance rule sharing
- Must handle zero-clamping explicitly for edge cases

Current observations and environment feedback always override this skill.