# Valve Action Prediction for V2 EQUAL Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict new water levels after opening V2 when tanks B and C are equal, using observed rules from trajectory H06.

## Possible Strategies
Apply the observed delta vector [0, 0, +1, 0] for V2 in EQUAL case, as documented in state-prediction-tk01-h06. This rule increases tank C by 1 while leaving other tanks unchanged.

## Retrieved Lessons
- From **state-prediction-tk01-h06**: V2 in EQUAL case increases C by 1 (e.g., [3,3,3,4] → [3,3,4,4]).
- From **valve-action-rule-application-based-on-tank-comparisons**: General framework for applying delta vectors based on comparison cases.
- From **state-prediction-tk01-h15/h17**: Confirmation that V2 rules depend on B-C comparison state.

## Execution Checklist
1. Confirm valve is V2 and comparison is EQUAL (B = C)
2. Apply delta vector [0, 0, +1, 0] to all tanks:
   - A: 7 + 0 = 7
   - B: 4 + 0 = 4
   - C: 4 + 1 = 5
   - D: 6 + 0 = 6
3. Clamp any negative values to 0 (not needed here)
4. Return final state [7, 4, 5, 6]

## Cautions
- This rule is specific to the EQUAL case for V2 and may not apply to other comparison states (HIGH/LOW).
- No rule data exists for V2 in HIGH or LOW cases in this context.
- Always verify against environment feedback if unexpected results occur.

Current observations and environment feedback always override this skill.