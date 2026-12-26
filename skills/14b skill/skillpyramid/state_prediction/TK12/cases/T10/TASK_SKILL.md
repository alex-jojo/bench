# Valve Action Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Water-level-state-prediction for valve operations using comparison-based delta vectors.

## Possible Strategies
1. Identify valve and connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare connected tanks to determine case (HIGH, EQUAL, LOW)
3. Apply valve-specific delta vector from rule table
4. Clamp negative values to zero

## Retrieved Lessons
- From **valve-action-rule-application**: Delta vectors must be applied to all four tanks simultaneously, with non-negative clamping.
- From **state-prediction-tk12-h16**: V1 EQUAL case uses delta [-1, 0, 0, 0] (A↓1, others unchanged).
- From **valve-action-comparison-based-prediction**: Comparison logic must strictly follow tank pairs assigned to each valve.

## Execution Checklist
1. Confirm valve is V1 (connected to A and B)
2. Verify comparison is EQUAL (A=3, B=3)
3. Apply delta vector [-1, 0, 0, 0] to all tanks:
   - A: 3 + (-1) = 2
   - B: 3 + 0 = 3
   - C: 4 + 0 = 4
   - D: 3 + 0 = 3
4. Clamp any negative values (none needed here)

## Cautions
- Only V1 is active; other valves remain closed
- Delta vectors are valve-specific and comparison-case dependent
- EQUAL case for V1 has been explicitly observed in trajectory H16
- Do not assume rules for unobserved cases (e.g., V1 HIGH/LOW without evidence)

Current observations and environment feedback always override this skill.