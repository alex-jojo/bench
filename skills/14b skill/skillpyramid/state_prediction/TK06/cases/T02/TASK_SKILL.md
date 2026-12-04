# Valve State Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specified valve (V1/V2/V3) based on tank comparison states (HIGH/EQUAL/LOW) and predefined delta rules.

## Possible Strategies
1. Identify valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare connected tanks to determine state (HIGH, EQUAL, LOW)
3. Apply valve-specific delta changes for that state
4. Clamp any negative values to zero

## Retrieved Lessons
- From **state-prediction-tk06-h04**: V2 HIGH (B > C) increases C by 1 and decreases D by 1. V2 EQUAL (B = C) increases A by 1.
- From **state-prediction-tk06-h08**: V2 LOW (B < C) increases A by 1, decreases C by 1, and decreases D by 1.
- From **valve-driven-state-prediction-pattern**: All changes apply simultaneously, with negative levels clamped to zero.

## Execution Checklist
1. Confirm valve is V2 and comparison state is LOW (B < C)
2. Apply delta changes:
   - A = A + 1
   - B = B (unchanged)
   - C = C - 1
   - D = D - 1
3. Clamp D to 0 if negative
4. Return final levels [A, B, C, D]

## Cautions
- No explicit rules for V2 LOW in some retrieved skills; inferred from V2 HIGH/EQUAL patterns and H08 evidence.
- Always clamp negative values to zero, even if D reaches -1 (e.g., from 0 → 0).
- Comparison state must be explicitly LOW for this rule set to apply.

Current observations and environment feedback always override this skill.