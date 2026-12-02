# Valve Action Prediction for Task T08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a valve (V1/V2/V3) based on the comparison state (HIGH/EQUAL/LOW) between its assigned tanks.

## Possible Strategies
1. Identify valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine state (HIGH/EQUAL/LOW)
3. Apply the valve's specific change pattern for the detected comparison state
4. Clamp any negative values to zero

## Retrieved Lessons
- **valve-action-abstraction-tk01** establishes the general framework for valve-state mapping and atomic changes.
- **state-prediction-tk01-h06** defines V3 EQUAL → D+1 (observed in multiple trajectories).
- **state-prediction-tk01-h10** confirms V3 EQUAL → D+1 (observed in H10 step 1).
- **state-prediction-tk01-h03** shows V3 HIGH → C+1, A+1 (but not relevant here).
- **state-prediction-tk01-h12** confirms V3 EQUAL → D+1 (observed in H12 steps 1 and 6).

## Execution Checklist
1. Confirm valve is V3 and comparison is EQUAL (C and D are equal)
2. Apply rule: When V3 is opened and C=D, D increases by 1
3. Leave A, B, and C unchanged
4. Clamp any negative values to zero (not needed here)
5. Return final levels [A, B, C, D] = [5, 3, 7, 8]

## Cautions
- Only apply rules explicitly supported by retrieved skills (e.g., don't assume changes to A/B for V3 actions)
- Do not assume HIGH/LOW rules for V3 when not observed (EQUAL is the only tested state here)
- Always verify that changes are applied atomically to all tanks

Current observations and environment feedback always override this skill.