# Valve Delta Rule Application for V3 LOW Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in [A, B, C, D] tanks after opening valve V3 with LOW comparison between C and D tanks.

## Possible Strategies
1. Confirm valve V3 activation
2. Verify LOW comparison between C (6) and D (7) tanks
3. Retrieve delta vector for V3-LOW case: [0, -1, +1, +1]
4. Apply delta to all four tanks with clamping

## Retrieved Lessons
- Use delta vector [0, -1, +1, +1] for V3 LOW comparison (from valve-delta-rule-comparison-cases)
- Apply changes simultaneously to all tanks
- Clamp negative results to 0

## Execution Checklist
1. Confirm valve action is V3
2. Verify C (6) < D (7) for LOW comparison
3. Apply delta vector [0, -1, +1, +1] to before state [2, 0, 6, 7]
4. Clamp negative values to 0

## Cautions
- Ensure comparison is between C and D tanks for V3
- Apply all deltas simultaneously using original before values
- Clamp results to minimum 0

Current observations and environment feedback always override this skill.