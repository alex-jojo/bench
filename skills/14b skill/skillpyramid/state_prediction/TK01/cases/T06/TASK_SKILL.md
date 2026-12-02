# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specified valve (V1, V2, or V3) based on initial levels and the comparison state (HIGH, EQUAL, LOW) between the valve's assigned tanks.

## Possible Strategies
1. Identify valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine comparison state between assigned tanks
3. Apply valve-specific change patterns for the detected comparison state
4. Clamp negative levels to zero
5. Return updated [A, B, C, D] levels

## Retrieved Lessons
- **valve-action-abstraction-tk01** establishes the framework for valve-comparison change mapping
- **state-prediction-tk01-h06** defines EQUAL and LOW rules but notes HIGH is untested
- **state-prediction-tk01-h10** provides observed rules for V2 HIGH: B+1, D+1
- **state-prediction-tk01-h17** confirms V2 LOW: B-1, C+1, D-1
- **state-prediction-tk01-h03** validates V2 EQUAL: C+1

## Execution Checklist
1. Confirm valve assignment:
   - V2 connects tanks B and C
2. Verify comparison state:
   - HIGH indicates B > C (current levels: B=8, C=3)
3. Apply V2 HIGH rule from observed trajectory H10:
   - B increases by 1 (8 → 9)
   - D increases by 1 (7 → 8)
   - A and C remain unchanged
4. Clamp any negative results to zero (not needed here)
5. Return final levels [4, 9, 3, 8]

## Cautions
- HIGH comparison rules for V2 are based on single trajectory observations
- No evidence for simultaneous changes to A or C in V2 actions
- Assume no external factors affect water levels
- Do not extrapolate to untested comparison states

Current observations and environment feedback always override this skill.