# Valve Comparison Delta Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water level changes after applying a valve action based on tank comparisons (HIGH/EQUAL/LOW).

## Possible Strategies
Apply valve-specific delta vectors based on tank comparison states using a rule table, then clamp results to non-negative values.

## Retrieved Lessons
- **valve-comparison-delta-framework**: Provides abstract framework for applying valve deltas based on comparison states.
- **state-prediction-tk10-h07**: Demonstrates handling of V1 actions with EQUAL comparison cases (though untested).
- **state-prediction-tk10-h14**: Shows valve action effects based on comparison cases, including V1 HIGH and V2 EQUAL/LOW.

## Execution Checklist
1. **Identify valve**: Confirm the valve (V1, V2, or V3) and its assigned tanks:
   - V1: Tanks A and B
   - V2: Tanks B and C
   - V3: Tanks C and D

2. **Determine comparison case**:
   - Compare the assigned tanks (A-B for V1, B-C for V2, C-D for V3).
   - Use HIGH (left > right), EQUAL (left = right), or LOW (left < right).

3. **Retrieve delta vector**:
   - Use predefined rules for the valve and comparison case. Example rules from observations:
     - **V1 (A-B) LOW**: `[0, -1, 0, +1]` (e.g., A=6, B=9 → B decreases by 1, D increases by 1)
     - **V2 (B-C) EQUAL**: `[0, -1, 0, +1]` (e.g., B=7, C=7 → B decreases by 1, D increases by 1)
     - **V1 (A-B) HIGH**: `[+1, 0, -1, +1]` (e.g., A=6, B=4 → A increases by 1, C decreases by 1, D increases by 1)

4. **Apply delta to all four tanks**:
   - Use the same delta vector for [A, B, C, D].
   - Example: If delta is `[0, -1, 0, +1]`, apply to all tanks: A remains, B decreases by 1, C remains, D increases by 1.

5. **Clamp negative values**:
   - If any tank level becomes negative, set it to 0.

## Cautions
- Requires access to a rule table mapping valve+comparison_case to delta vectors.
- Assumes no negative level constraints during intermediate steps.
- Unobserved cases (e.g., V1 EQUAL, V2 HIGH) may require additional data or assumptions.
- If no rule exists for the valve-comparison case, the prediction cannot be made accurately.

Current observations and environment feedback always override this skill.