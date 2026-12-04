# Valve State Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A-D after opening valve V2, based on the comparison state (HIGH/EQUAL/LOW) between tanks B and C.

## Possible Strategies
Evaluate the comparison state between B and C using the valve-comparison-state-evaluator, then apply V2-specific rules for the EQUAL state.

## Retrieved Lessons
- From state-prediction-tk07-h01: When V2 is EQUAL (B=C), decrease A by 1 and increase D by 1.
- From state-prediction-tk07-h12: Confirms V2 EQUAL rule as A-1, D+1.
- From valve-comparison-state-evaluator: Ensures accurate evaluation of B vs C comparison.

## Execution Checklist
1. Evaluate comparison state between B and C using valve-comparison-state-evaluator
2. For V2 with EQUAL state:
   - Decrease tank A by 1
   - Increase tank D by 1
3. Clamp any negative levels to 0
4. Return final levels [A, B, C, D]

## Cautions
- Only applies to V2 with EQUAL comparison state (B=C)
- Does not handle untested scenarios (e.g., V2 with HIGH or LOW states)
- Requires explicit comparison state evaluation before applying changes

Current observations and environment feedback always override this skill.