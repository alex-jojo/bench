# Valve Action Prediction for V1 LOW Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A, B, C, D after opening V1 when A < B (LOW comparison case)

## Possible Strategies
Apply the delta vector [-1, +1, 0, 0] to the initial state [0, 1, 5, 8] based on observed rules from trajectory H06

## Retrieved Lessons
- From "state-prediction-tk01-h06": When V1 is opened and A < B (LOW), the delta vector is [-1, +1, 0, 0] (e.g., A=3, B=4 → A-1, B+1)
- From "valve-action-rule-application-based-on-tank-comparisons": The general workflow of identifying valve, determining comparison case, applying delta vector, and clamping negative values

## Execution Checklist
1. Confirm valve action is V1
2. Verify comparison case is LOW (A < B)
3. Apply delta vector [-1, +1, 0, 0] to all tanks:
   - A: max(0, 0 + (-1)) = 0
   - B: 1 + 1 = 2
   - C: 5 + 0 = 5
   - D: 8 + 0 = 8
4. Ensure no tank level is negative after application

## Cautions
- This rule is specific to V1's LOW case (A < B) and may not apply to other comparison cases
- Assumes the rule table includes this specific V1-LOW delta vector
- If unexpected results occur, verify with additional test cases or rule table updates

Current observations and environment feedback always override this skill.