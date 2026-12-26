# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after opening a specific valve (V1, V2, or V3) based on comparison cases (HIGH, EQUAL, LOW) and predefined delta vectors.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison case (HIGH, EQUAL, LOW) based on initial tank levels
3. Apply the corresponding delta vector from predefined rules
4. Clamp negative values to zero after applying changes

## Retrieved Lessons
- **valve-action-delta-rules-abstraction** provides the general framework for delta application and zero clamping.
- **state-prediction-tk04-h06** demonstrates V2 HIGH case handling with delta [+1, -1, +1, 0].
- **state-prediction-tk04-h15** confirms V2 HIGH case delta [+1, -1, +1, 0] through multiple trajectory observations.
- **state-prediction-tk04-h07** validates V2 HIGH case with consistent delta application across multiple examples.

## Execution Checklist
1. Confirm valve assignment (V2: B-C comparison)
2. Verify initial state matches HIGH case (B=9 > C=1)
3. Apply delta vector [+1, -1, +1, 0] to all tanks:
   - A: 7 + 1 = 8
   - B: 9 - 1 = 8
   - C: 1 + 1 = 2
   - D: 8 + 0 = 8
4. Clamp any negative values to zero (not needed here)
5. Output final state [8, 8, 2, 8]

## Cautions
- Only applies to single-valve operations (no concurrent valve actions)
- Delta vectors are valve/comparison-case specific (V2 HIGH ≠ V2 LOW)
- Zero clamping must be explicitly applied to prevent negative levels
- Rules are based on observed patterns and may not generalize to untested cases

Current observations and environment feedback always override this skill.