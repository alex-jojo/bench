# Valve Action Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in tanks A, B, C, D after opening valve V3, given the initial levels and comparison state between tanks C and D.

## Possible Strategies
1. Identify the valve's assigned tanks (C and D for V3).
2. Compare the initial levels of C and D to determine the state (LOW in this case).
3. Apply the pre-defined adjustment pattern for V3 in the LOW state.
4. Clamp results to non-negative values if necessary.

## Retrieved Lessons
- From `valve-action-rules-based-on-tank-comparisons`: When V3 is opened and C < D (LOW), B increases by 1.
- From `state-prediction-tk11-h12`: Confirmed that for V3 in LOW state (C < D), B increases by 1.
- From `state-prediction-tk11-h11`: No conflicting rules for V3 in LOW state; only B is adjusted.

## Execution Checklist
1. **Identify Valve Pair**: V3 affects tanks C and D.
2. **Determine Comparison State**: C=1, D=9 → LOW (C < D).
3. **Apply Rule-Based Changes**: 
   - B increases by 1 (from 7 to 8).
   - A, C, D remain unchanged.
4. **Clamp Levels**: All resulting levels are non-negative.

## Cautions
- Assumes the rule for V3 in LOW state is accurate (B increases by 1). No evidence for other changes.
- No changes to A, C, or D are expected for V3 in LOW state based on retrieved rules.
- If unexpected changes occur, re-evaluate based on environment feedback.

Current observations and environment feedback always override this skill.