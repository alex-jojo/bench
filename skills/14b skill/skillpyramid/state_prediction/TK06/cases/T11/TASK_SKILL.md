# Valve Action Prediction for V3-High Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening V3 when comparison between C and D is HIGH (C > D)

## Possible Strategies
Apply valve-specific delta rules based on tank comparison states using predefined change vectors from observed patterns in H05 and H09 trajectories.

## Retrieved Lessons
- valve-action-rules-based-on-tank-comparison-cases: General pattern for valve actions based on tank comparison cases
- valve-action-abstract-pattern-based-on-comparison-cases: Defines delta application workflow for valve actions
- state-prediction-tk06-h05: Observed V3-HIGH delta pattern [0, +1, -1, +1]
- state-prediction-tk06-h09: Confirmed V3-HIGH delta pattern [0, +1, -1, +1]

## Execution Checklist
1. Confirm valve V3 is specified (assigned to tanks C and D)
2. Verify comparison case is HIGH (C > D) using initial levels [5, 1, 8, 4] → C=8 > D=4
3. Apply delta vector [0, +1, -1, +1] to all four tanks:
   - A: 5 + 0 = 5
   - B: 1 + 1 = 2
   - C: 8 - 1 = 7
   - D: 4 + 1 = 5
4. Clamp negative values to zero (not needed here)
5. Return final state [5, 2, 7, 5]

## Cautions
- Requires accurate delta vector for V3-HIGH case (confirmed by H05 and H09 trajectories)
- Assumes no additional environmental factors beyond stated rules
- Does not account for unresolved EQUAL cases or untested scenarios
- Only applies to V3 with C > D comparison

Current observations and environment feedback always override this skill.