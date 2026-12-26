# Valve Adjustment Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the new water levels in tanks A, B, C, D after opening valve V2 based on the comparison state between its connected tanks (B and C).

## Possible Strategies
1. Identify valve V2's assigned tanks (B and C)
2. Compare B and C levels to determine the state (HIGH, EQUAL, LOW)
3. Apply the observed adjustment pattern for V2 under HIGH comparison
4. Enforce zero-boundary constraints on all tanks

## Retrieved Lessons
- From *state-prediction-tk02-h16*: When V2 is opened and B is HIGH compared to C, A decreases by 1 while other tanks remain unchanged (evidence: [1,8,5,11] → [0,8,5,11])
- From *valve-adjustment-based-on-tank-comparison*: Only the specified valve operates, and changes must be applied simultaneously with zero-boundary checks
- From *state-prediction-tk02-h06*: V2 adjustments under LOW comparison involve multiple tanks, but this is not applicable for HIGH comparisons

## Execution Checklist
1. Confirm valve assignment: V2 connects tanks B and C
2. Validate comparison state: B (7) > C (4) → HIGH
3. Apply adjustment: Decrease A by 1 (from 1 → 0), leave B, C, D unchanged
4. Enforce zero-boundary: A becomes 0 (valid), no other tanks fall below zero
5. Final levels: [0, 7, 4, 8]

## Cautions
- Adjustment rules for V2 under HIGH comparison are derived from limited evidence (h16)
- No observed data for V2 when B is EQUAL to C
- Zero-boundary checks are required for all tanks after adjustments
- Conflicting rules exist in other skills (e.g., h13 suggests decreasing B under HIGH, but h16 shows A decreasing)

Current observations and environment feedback always override this skill.