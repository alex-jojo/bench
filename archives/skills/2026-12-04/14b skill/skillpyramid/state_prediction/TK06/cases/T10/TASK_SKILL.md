# Valve-Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3), based on the comparison state (HIGH, EQUAL, LOW) of the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Compare the assigned tanks' levels to determine the state (HIGH, EQUAL, LOW).
3. Apply the valve's predefined change pattern for that state, using rules derived from tested trajectories.
4. Clamp any negative tank levels to zero after applying changes.

## Retrieved Lessons
- **state-prediction-tk06-h04**: Confirmed V2 behavior for HIGH (C+1, D-1) and EQUAL (A+1). V1 rules are untested.
- **state-prediction-tk06-h08**: Confirmed V1 HIGH (A+1, C-1, D+1) and V2 LOW (B+1, C-1, D-1). V1 EQUAL/LOW and V3 EQUAL/HIGH are untested.
- **valve-driven-state-prediction-pattern**: Abstract schema for valve actions: apply simultaneous changes to all tanks based on comparison state.
- **state-prediction-tk06-h17**: Confirmed V2 HIGH (C+1, D-1) and V3 LOW (B+1, D-1). V1 EQUAL/LOW and V2 EQUAL are untested.
- **state-prediction-tk06-h19**: Confirmed V1 LOW (A-1) and V3 HIGH (C-1, D+1). V1 EQUAL and V2 HIGH (with D change) are untested.

## Execution Checklist
1. **Identify Valve and Tanks**: For V1, compare A and B.
2. **Determine Comparison State**: Given the initial levels [9,9,5,3], A and B are EQUAL.
3. **Apply Rule for V1 EQUAL**:
   - No explicit rule exists for V1 EQUAL in retrieved skills.
   - Caution: Assume no change (all tanks remain unchanged) as a fallback, given lack of data.
4. **Clamp Levels**: Ensure no negative values (not needed here).
5. **Final Result**: [9,9,5,3].

## Cautions
- No explicit rule exists for V1 EQUAL in retrieved skills. Assumption of no change is based on similar EQUAL cases (e.g., V3 EQUAL in state-prediction-tk06-h19).
- Untested scenarios (V1 EQUAL/LOW, V2 EQUAL, V3 EQUAL/HIGH) may require additional data.
- Changes apply to all tanks simultaneously, even if only the valve's assigned tanks are compared.

Current observations and environment feedback always override this skill.