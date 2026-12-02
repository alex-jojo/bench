# Valve Action Prediction for V3 (HIGH Comparison)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening valve V3 when the comparison between tanks C and D is HIGH (C > D).

## Possible Strategies
1. Identify valve V3's assigned tanks (C and D)
2. Confirm the comparison state is HIGH (C > D)
3. Apply the predefined change pattern for V3-HIGH from observed trajectories
4. Clamp any negative values to zero

## Retrieved Lessons
- From `state-prediction-tk01-h03`: When V3 is opened and C > D (HIGH), A and C increase by 1 while B and D remain unchanged. Observed in steps 2 and 5 of trajectory H03.
- From `valve-action-abstraction-tk01`: Changes for V3-HIGH may affect non-local tanks (A and C) in addition to the assigned tanks (C and D).
- From `state-prediction-tk01-h12`: While this skill only defines V3-EQUAL behavior, it confirms that V3 changes are applied atomically to all tanks.

## Execution Checklist
1. Validate input: [A=5, B=7, C=6, D=2] with action V3 and comparison HIGH
2. Confirm V3 is assigned to tanks C and D
3. Apply change pattern: A+1, C+1, B+0, D+0
4. Clamp values: All results are non-negative
5. Output final levels: [6, 7, 7, 2]

## Cautions
- The HIGH case for V3 is not explicitly defined in all retrieved skills, but patterns from trajectory H03 are used.
- Negative clamping is mandatory but not explicitly mentioned in some skills.
- This solution assumes the observed pattern from H03 applies to this scenario.

Current observations and environment feedback always override this skill.