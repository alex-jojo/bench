# Valve Action Prediction for EQUAL Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening valve V1 when the comparison between tanks A and B is EQUAL.

## Possible Strategies
Apply valve-specific rules based on tank comparison states (EQUAL in this case) to compute simultaneous level adjustments for V1 (A-B pair), ensuring non-negative results.

## Retrieved Lessons
- From `valve-action-rules-based-on-tank-comparisons`: When a valve is opened, changes are applied simultaneously to all tanks, with adjustments limited to -1, 0, or +1 per tank, and levels clamped to zero if negative.
- From `state-prediction-tk11-h05`: For V1 in EQUAL case, A decreases by 1 and B increases by 1.
- From `state-prediction-tk11-h08`: Confirms V1 EQUAL case behavior (A decreases, B increases) and specifies no changes to C or D in this scenario.

## Execution Checklist
1. **Identify Valve Pair**: V1 affects tanks A and B.
2. **Determine Comparison State**: Given as EQUAL (A = B).
3. **Apply Rule-Based Changes**:
   - A decreases by 1.
   - B increases by 1.
   - C and D remain unchanged.
4. **Clamp Levels**: Ensure no tank level drops below zero (not needed here as initial levels are 9 and 9).

## Cautions
- This skill assumes the EQUAL case for V1 and does not account for other comparison states (HIGH/LOW) or other valves (V2/V3).
- Changes to C and D are not observed in EQUAL cases for V1, but this may vary in untested scenarios.

Current observations and environment feedback always override this skill.