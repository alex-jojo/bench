# Valve Action Prediction for EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a valve when the pre-action comparison between its assigned tanks is EQUAL.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Check the pre-action comparison state (EQUAL in this case)
3. Apply the valve-specific adjustment rules for EQUAL comparisons
4. Clamp any negative values to zero

## Retrieved Lessons
- From **state-prediction-tk12-h07**: When V1 is opened and A=B (EQUAL), A decreases by 1 while B, C, D remain unchanged. Observed in trajectory H07 step 2: [8,8,6,5] → [7,8,6,5].
- From **valve-action-rules-based-on-tank-comparison-states**: The schema requires applying predefined changes based on comparison states, with deterministic rules for tested cases.

## Execution Checklist
1. Confirm valve assignment: V1 affects tanks A and B
2. Validate pre-action comparison: A=1, B=1 → EQUAL
3. Apply V1's EQUAL rule: Decrease A by 1, leave B/C/D unchanged
4. Clamp values: A=1-1=0 (valid), B=1, C=8, D=6

## Cautions
- Only applies to tested EQUAL cases for V1 (no data for other valves in this state)
- Assumes no external interference beyond the specified valve action
- Does not account for untested scenarios (e.g., V1 with A=B but different initial levels)

Current observations and environment feedback always override this skill.