# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on predefined delta rules tied to tank comparison cases (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3) and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D).
2. Determine the comparison case (HIGH, EQUAL, or LOW) for the assigned tank pair using the "before" state.
3. Retrieve the delta vector for the valve and comparison case from a predefined rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **valve-action-delta-rules-abstraction** provides the general framework for applying delta vectors based on valve-comparison pairs.
- **state-prediction-tk04-h07** confirms that for V1 in the HIGH case, the delta is [+1, 0, -1, +1], and for V2 in HIGH, it is [+1, -1, +1, 0].
- **state-prediction-tk04-h20** indicates that for V2 in LOW, the delta is [0, 0, 0, +1], and for V1 in LOW, it is [0, +1, 0, 0].

## Execution Checklist
1. **Identify Valve**: Confirm the action is V1 (assigned to A-B).
2. **Determine Comparison Case**: 
   - A = 2, B = 2 → Comparison is EQUAL.
3. **Retrieve Delta Vector**: 
   - Based on retrieved skills, V1 in EQUAL case has no explicit delta in provided examples. However, the general rule from "valve-action-delta-rules-abstraction" requires applying a predefined delta vector. If no rule exists, assume no change (delta = [0, 0, 0, 0]).
4. **Apply Delta Vector**: 
   - For EQUAL case, assume delta = [0, 0, 0, 0].
   - Apply to all tanks: [2+0, 2+0, 1+0, 2+0] = [2, 2, 1, 2].
5. **Clamp Values**: No clamping needed as all values are non-negative.

## Cautions
- Requires explicit delta rules for each valve-comparison pair. If unobserved, assumptions may lead to inaccuracies.
- Assumes no external environmental interference beyond the specified valve action.
- Depends on accurate initial state observation. If the initial state is incorrect, the prediction will be invalid.

Current observations and environment feedback always override this skill.