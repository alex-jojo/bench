# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after opening a valve (V1, V2, or V3) based on predefined delta rules tied to tank comparisons (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve and its assigned tanks
2. Compare the tank levels to determine the case (HIGH, EQUAL, LOW)
3. Apply the corresponding delta vector from the rule table
4. Clamp negative values to zero

## Retrieved Lessons
- From *valve-action-delta-rules-abstraction*: General framework for valve actions and delta application
- From *state-prediction-tk04-h07*: Observed rule for V2 in EQUAL case: `[0, +1, +1, 0]`
- From *state-prediction-tk04-h20*: Comparison-based behavior rules for valves

## Execution Checklist
1. **Identify valve**: V2 (assigned to B and C)
2. **Compare tanks**: B=9 and C=9 → EQUAL
3. **Apply delta**: Use rule from h07 for V2 EQUAL: `[0, +1, +1, 0]`
4. **Calculate next state**:
   - A: 8 + 0 = 8
   - B: 9 + 1 = 10
   - C: 9 + 1 = 10
   - D: 8 + 0 = 8
5. **Clamp negatives**: All values ≥ 0

## Cautions
- Only applies to observed comparison cases (EQUAL for V2 in this case)
- Assumes no external interference during valve operation
- Delta rules are specific to valve-comparison pairs and may not generalize
- Unobserved cases (e.g., V2 HIGH or LOW) require different rules

Current observations and environment feedback always override this skill.