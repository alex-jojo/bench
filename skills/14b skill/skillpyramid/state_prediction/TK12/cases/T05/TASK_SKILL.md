# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specific valve, based on predefined delta vectors for each valve-comparison-case pair.

## Possible Strategies
1. Identify the valve and its connected tanks (V1: A-B, V2: B-C, V3: C-D).
2. Determine the comparison case (HIGH, EQUAL, LOW) between the connected tanks.
3. Retrieve the corresponding delta vector from the rule table for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously, clamping any negative values to zero.

## Retrieved Lessons
- **valve-action-rule-application**: Apply predefined delta vectors based on tank comparisons and valve type.
- **valve-action-comparison-based-prediction**: Use comparison states (HIGH, EQUAL, LOW) to determine delta vectors for each valve.
- **state-prediction-tk12-h15**: Observed rules for V3-HIGH (delta [0, +1, -1, 0]), but EQUAL cases are unresolved.
- **state-prediction-tk12-h20**: Confirmed V3-HIGH delta, but EQUAL cases remain untested.

## Execution Checklist
1. **Identify Valve and Tanks**: For V3, compare tanks C and D.
2. **Determine Comparison Case**: Given [A=5, B=4, C=5, D=5], C and D are EQUAL.
3. **Retrieve Delta Vector**: No explicit rule exists for V3-EQUAL in retrieved data.
4. **Apply Delta Vector**: If no rule is available, assume no change (delta [0, 0, 0, 0]) or seek additional rule data.
5. **Clamp Negative Values**: Ensure no tank level falls below zero.

## Cautions
- **Unobserved Cases**: EQUAL for V3 is untested in retrieved skills; assume zero delta only if no other data is available.
- **Rule Table Dependency**: Requires access to a complete rule table for all valve-comparison pairs.
- **Simultaneous Updates**: Apply all deltas at once to avoid intermediate state inconsistencies.

Current observations and environment feedback always override this skill.