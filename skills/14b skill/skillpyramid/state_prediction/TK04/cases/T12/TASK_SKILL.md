# Valve Action State Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks (A, B, C, D) after opening valve V2, based on the comparison between tanks B and C and predefined delta rules.

## Possible Strategies
1. Identify valve V2's assigned tanks (B and C)
2. Determine comparison case (HIGH, EQUAL, LOW) from initial state
3. Retrieve delta vector for V2-HIGH from rule table
4. Apply delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- From "valve-action-delta-rules-abstraction": Delta vectors must be applied to all four tanks simultaneously, with negative levels clamped to zero.
- From "state-prediction-tk04-h20": V2-HIGH case uses delta [+1, -1, +1, 0] (A↑, B↓, C↑, D unchanged).
- From "state-prediction-tk04-h07": Confirmed V2-HIGH delta [+1, -1, +1, 0] in multiple trajectories.

## Execution Checklist
1. Confirm initial state [A=2, B=8, C=3, D=5] and action V2
2. Compare B (8) and C (3) → HIGH (B > C)
3. Apply delta vector for V2-HIGH: [+1, -1, +1, 0]
   - A: 2 + 1 = 3
   - B: 8 - 1 = 7
   - C: 3 + 1 = 4
   - D: 5 + 0 = 5
4. Clamp any negative values to zero (not needed here)
5. Output final state [3, 7, 4, 5]

## Cautions
- Assumes delta rules are accurate for V2-HIGH case
- No rules exist for V2-EQUAL or V2-LOW in this context
- Negative tank levels are clamped to zero as required

Current observations and environment feedback always override this skill.