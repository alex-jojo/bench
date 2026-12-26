# Valve Action Prediction for TK12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve (V1, V2, or V3) based on pre-defined rules tied to tank comparison states (HIGH, LOW, EQUAL).

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the assigned tanks to determine the state (HIGH, LOW, EQUAL)
3. Apply the valve-specific change pattern for that state
4. Clamp any negative tank levels to zero

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison-states**: Valve behavior is determined by comparing assigned tanks and applying predefined changes based on the comparison result (HIGH, LOW, EQUAL).
- **state-prediction-tk12-h07**: For V3 (C-D) when C > D (HIGH), increases B by 1, decreases C by 1, others unchanged.
- **state-prediction-tk12-h09**: Confirms V3 HIGH (C > D) applies `[0, +1, -1, 0]` (A:0, B:+1, C:-1, D:0).

## Execution Checklist
1. Confirm valve assignment: V3 connects tanks C and D.
2. Compare C (7) and D (3) → HIGH (C > D).
3. Apply V3 HIGH rule: 
   - A remains 2
   - B increases by 1 → 4 + 1 = 5
   - C decreases by 1 → 7 - 1 = 6
   - D remains 3
4. Clamp all values to ≥0 (no changes needed here).

## Cautions
- Only applies to tested comparison states (HIGH for V3 in this case). Untested scenarios (e.g., V3 with EQUAL or LOW) require different rules.
- Changes to non-assigned tanks (e.g., B for V3) are part of the fixed pattern and must be applied as observed.
- Always verify against the latest trajectory evidence for valve-specific rules.

Current observations and environment feedback always override this skill.