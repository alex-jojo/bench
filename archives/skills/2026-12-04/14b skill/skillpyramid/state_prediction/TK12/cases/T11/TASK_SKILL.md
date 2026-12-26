# Valve Action Prediction for TK12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in four tanks (A, B, C, D) after opening a specified valve (V1, V2, V3) based on the comparison state (HIGH, LOW, EQUAL) of its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Compare the levels of the assigned tanks to determine the comparison state (HIGH, LOW, EQUAL).
3. Apply the valve-specific delta changes for the observed comparison state.
4. Clamp any resulting negative levels to zero.

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison-states**: Valve behavior is determined by comparing assigned tanks and applying predefined changes for HIGH, LOW, or EQUAL states.
- **state-prediction-tk12-h07**: For V3 when C > D (HIGH), B increases by 1 and C decreases by 1, others unchanged.
- **state-prediction-tk12-h05**: Confirms V3 HIGH (C > D) decreases C by 1 and increases B by 1.
- **state-prediction-tk12-h10**: Provides examples of V3 behavior, though primarily for LOW states.

## Execution Checklist
1. Confirm valve assignment: V3 operates on tanks C and D.
2. Compare C and D levels: Given [5, 4, 9, 1], C = 9, D = 1 → C > D (HIGH).
3. Apply V3 HIGH rule: B increases by 1, C decreases by 1, A and D remain unchanged.
4. Calculate new levels: A = 5, B = 4 + 1 = 5, C = 9 - 1 = 8, D = 1.
5. Clamp to zero if needed: All values are non-negative.

## Cautions
- Valve rules depend on specific comparison states (HIGH, LOW, EQUAL).
- Ensure deltas do not produce negative levels (clamp to zero if necessary).
- Fixed rules may vary between instances; rely on observed patterns for the current task.
- Conflicting rules in retrieved skills (e.g., V3 HIGH behavior) are resolved by prioritizing consistent evidence from multiple trajectories (e.g., h07 and h05 both show B +1, C -1).

Current observations and environment feedback always override this skill.