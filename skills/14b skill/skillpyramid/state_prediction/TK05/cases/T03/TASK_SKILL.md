# Valve Action Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after opening a valve, based on pre-defined comparison-based transition rules.

## Possible Strategies
1. Identify valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine state (HIGH/EQUAL/LOW)
3. Apply the corresponding four-tank change pattern from validated rules
4. Clamp negative values to zero

## Retrieved Lessons
- From `state-prediction-tk05-h06`: When V2 is opened and B=C (EQUAL), the pattern is A-1, C+1, D-1
- From `state-prediction-tk05-h02`: Confirms V2 EQUAL case causes A-1, C+1, D-1
- From `valve-action-comparison-based`: General framework for applying comparison-based state transitions

## Execution Checklist
1. Validate valve assignment: V2 connects B and C
2. Confirm comparison state: B=5, C=5 → EQUAL
3. Apply rule: A-1, C+1, D-1 (B remains unchanged)
4. Calculate new levels:
   - A: 9-1 = 8
   - B: 5 (unchanged)
   - C: 5+1 = 6
   - D: 7-1 = 6
5. Clamp values: All results ≥ 0

## Cautions
- Only apply rules for the specific valve and comparison state
- Do not assume changes for tanks not connected to the valve
- Always clamp negative values to zero
- Verify against multiple validated rules for the same scenario

Current observations and environment feedback always override this skill.