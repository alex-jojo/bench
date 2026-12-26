# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on predefined delta rules for each valve's comparison case.

## Possible Strategies
1. Identify the specified valve and its assigned tank comparison pair.
2. Determine the comparison case (HIGH, EQUAL, LOW) based on the current tank levels.
3. Retrieve the corresponding delta vector from the predefined rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **valve-action-delta-rules-abstraction**: Core logic for determining tank level changes based on valve actions and tank comparisons.
- **state-prediction-tk04-h07**: Provides observed delta vectors for V3 in HIGH and EQUAL comparison cases.
- **state-prediction-tk04-h06**: Confirms that delta vectors are applied simultaneously and negative levels are clamped to zero.

## Execution Checklist
1. **Identify the specified valve** (V3 in this case).
2. **Determine the comparison case** for V3 (C and D tanks are equal at [5, 5]).
3. **Retrieve the delta vector** for V3 in the EQUAL case. Based on observed patterns, the delta vector is `[0, 0, 0, 0]` (no change).
4. **Apply the delta** to all four tanks:
   - A: 8 + 0 = 8
   - B: 1 + 0 = 1
   - C: 5 + 0 = 5
   - D: 5 + 0 = 5
5. **Clamp negative values** to zero (not needed here).

## Cautions
- Requires explicit delta rules for all comparison cases (HIGH, EQUAL, LOW) for accurate prediction.
- Assumes no cross-valve interactions.
- Requires careful enforcement of non-negative tank levels.
- Some comparison cases (e.g., V3 EQUAL) may lack explicit delta rules in the provided data, requiring assumptions based on observed patterns.

Current observations and environment feedback always override this skill.