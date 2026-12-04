# Valve Action Prediction for TK12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specific valve, based on initial levels and the comparison state of the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Compare the levels of the assigned tanks to determine the comparison state (HIGH, LOW, EQUAL).
3. Apply the valve-specific change pattern for the observed comparison state.
4. Clamp any negative values to zero.

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison-states**: Valve behavior is determined by comparing assigned tanks and applying predefined changes based on the comparison state.
- **state-prediction-tk12-h05**: When V1 is opened and A ≥ B (EQUAL or HIGH), A decreases by 1, B remains the same, and in some cases, C increases by 1 while D decreases by 1.
- **state-prediction-tk12-h07**: When V1 is opened and A = B (EQUAL), A decreases by 1, and other tanks remain unchanged.
- **state-prediction-tk12-h10**: V1's behavior for HIGH (A > B) involves A-1, B same, C+1, D-1, but EQUAL behavior is untested.

## Execution Checklist
1. Confirm the valve being opened (V1 in this case).
2. Compare the levels of tanks A and B:
   - Current levels: A = 3, B = 3 → EQUAL.
3. Apply the change pattern for V1 when A = B:
   - Based on **state-prediction-tk12-h07**, A decreases by 1, and other tanks remain unchanged.
   - Alternative patterns from **state-prediction-tk12-h05** (C+1, D-1) are inconsistent with other evidence.
4. Update all tank levels:
   - A: 3 - 1 = 2
   - B: 3 (unchanged)
   - C: 4 (unchanged)
   - D: 3 (unchanged)
5. Clamp values to zero if negative (not needed here).

## Cautions
- Inconsistent rules exist for V1 EQUAL (some evidence shows C+1/D-1, others show no change).
- Prioritize patterns from **state-prediction-tk12-h07** as it directly tests EQUAL for V1.
- Assume no changes to tanks outside the valve's assignment unless explicitly stated.
- If future evidence contradicts this prediction, update the rule accordingly.

Current observations and environment feedback always override this skill.