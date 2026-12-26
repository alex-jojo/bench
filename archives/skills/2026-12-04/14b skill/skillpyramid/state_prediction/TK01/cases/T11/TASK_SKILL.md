# Valve Effect Prediction for V2-High

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V2 when B > C (HIGH comparison) based on observed patterns from prior trajectories.

## Possible Strategies
1. Identify V2's assigned tanks (B and C)
2. Confirm HIGH comparison (B > C)
3. Apply observed delta pattern for V2-HIGH: B+1, D+1
4. Clamp any negative values to zero

## Retrieved Lessons
- From **state-prediction-tk01-h10**: V2-HIGH increases B and D by 1
- From **valve-action-abstraction-tk01**: Changes are applied atomically to all tanks based on valve/comparison state
- From **state-prediction-tk01-h06**: EQUAL/LOW patterns suggest localized changes, but HIGH requires specific rules

## Execution Checklist
1. Verify valve assignment: V2 connects B and C
2. Confirm comparison state: B (6) > C (5) = HIGH
3. Apply delta: 
   - B = 6 + 1 = 7
   - D = 9 + 1 = 10
   - A and C remain unchanged (2, 5)
4. Clamp any negative values (not needed here)
5. Final levels: [2, 7, 5, 10]

## Cautions
- This pattern is derived from limited trajectory data (H10)
- No observed evidence for V2-HIGH effects on A or C
- Assume no cross-valve interactions (only V2 active)
- Always verify against environment feedback if available

Current observations and environment feedback always override this skill.