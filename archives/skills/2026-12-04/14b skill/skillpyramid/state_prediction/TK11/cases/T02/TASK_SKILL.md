# Valve Action Prediction for V1-LOW

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening V1 when A < B (LOW comparison state), applying fixed delta changes to A and B while preserving C and D.

## Possible Strategies
1. Confirm A < B comparison state
2. Apply V1-LOW rule: A increases by 1, B decreases by 1
3. Clamp levels to zero if negative
4. Leave C and D unchanged

## Retrieved Lessons
- From "valve-action-rules-based-on-tank-comparisons": V1 affects A-B pair with state-dependent changes
- From "state-prediction-tk11-h05": Confirmed V1-LOW pattern of A+1, B-1 in multiple trajectories
- From "state-prediction-tk11-h15": Verified V1-LOW adjustment pattern across distinct scenarios

## Execution Checklist
1. Validate input: [A, B, C, D] = [2, 5, 9, 3]
2. Confirm comparison state: A=2 < B=5 → LOW
3. Apply changes:
   - A = max(2 + 1, 0) = 3
   - B = max(5 - 1, 0) = 4
   - C remains 9
   - D remains 3
4. Return final levels: [3, 4, 9, 3]

## Cautions
- Assumes fixed delta rules for V1-LOW (A+1, B-1)
- Does not account for potential D changes observed in some trajectories
- May not generalize to other valves or comparison states

Current observations and environment feedback always override this skill.