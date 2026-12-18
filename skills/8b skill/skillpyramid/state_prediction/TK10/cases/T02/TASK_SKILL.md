# Valve Delta Application for V2-HIGH Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening valve V2 when the comparison between B and C tanks is HIGH (B > C) using predefined delta vectors for parallel updates.

## Possible Strategies
1. Confirm valve V2 activation and identify connected tanks B and C
2. Compare B and C values to verify HIGH case (B > C)
3. Apply delta vector [1, -1, 0, -1] for V2-HIGH case
4. Update all four tanks simultaneously with clamping to zero
5. Return new state [A', B', C', D']

## Retrieved Lessons
- **Valve V2-HIGH Delta Vector:** [1, -1, 0, -1] (from state-prediction-tk10-h16 and state-prediction-tk10-h15)
- **Parallel Delta Application:** Ensure all tanks are updated simultaneously (delta-vector-application)
- **Clamping Rule:** Set negative values to zero (state-prediction-tk10-h07)

## Execution Checklist
- **Valve Identification:** Confirm action is V2
- **Comparison Check:** Verify B (8) > C (4) for HIGH case
- **Delta Vector Application:** Apply [1, -1, 0, -1] to [A, B, C, D]
- **Simultaneous Updates:** Calculate all four tanks at once
- **Clamping:** Ensure no tank level < 0

## Cautions
- Assumes correct delta vector mapping for V2-HIGH
- Requires valid before-state input
- No partial updates; all deltas applied at once

Current observations and environment feedback always override this skill.