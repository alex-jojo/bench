# Valve Action Prediction for TK11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water level changes after opening a valve (V1, V2, or V3) based on pairwise tank comparisons (HIGH, EQUAL, LOW) and predefined adjustment rules.

## Possible Strategies
Use valve-specific rules for tank adjustments based on comparison states (HIGH/EQUAL/LOW), applying simultaneous changes to connected tanks while respecting non-negative constraints. For V2 (B-C comparison), EQUAL state triggers specific adjustments observed in trajectory H02.

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparisons**: Provides schema for valve-specific adjustments based on comparison states.
- **state-prediction-tk11-h02**: Shows V2 EQUAL triggers A+1, B-1, D+1 while C remains unchanged (e.g., [4,3,3,3] → [5,2,3,4]).

## Execution Checklist
1. **Identify Valve Pair**: V2 connects B and C.
2. **Determine Comparison State**: B = C (EQUAL) at [9,4,4,2].
3. **Apply Rule**: From trajectory H02, EQUAL triggers:
   - A increases by 1 (9 → 10)
   - B decreases by 1 (4 → 3)
   - D increases by 1 (2 → 3)
   - C remains unchanged (4 → 4)
4. **Clamp Levels**: Ensure no negative values (all changes are valid here).

## Cautions
- Rules are derived from limited trajectories (e.g., H02). Unobserved scenarios (e.g., V2 EQUAL with different initial levels) may have different outcomes.
- Always verify against current environment feedback if available.

Current observations and environment feedback always override this skill.