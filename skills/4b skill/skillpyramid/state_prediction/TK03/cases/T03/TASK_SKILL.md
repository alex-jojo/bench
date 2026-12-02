# Valve-Driven Level Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on comparisons between its assigned tanks and predefined valve effects.

## Possible Strategies
1. **Evaluate the comparison** between the two tanks controlled by the valve (HIGH, EQUAL, LOW).
2. **Apply the valve's specific rules** for the comparison type to calculate changes for the relevant tanks.
3. **Update levels** simultaneously, ensuring non-negative values.

## Retrieved Lessons
- **V1 (A, B)**: When comparison is EQUAL, both A and B increase by +1.
- **V2 (B, C)**: When comparison is EQUAL, both B and C increase by +1.
- **V3 (C, D)**: When comparison is EQUAL, C decreases by -1, D remains unchanged.

## Execution Checklist
- **Compare tanks**: For V1, check if A equals B. In this case, [9,9] → EQUAL.
- **Apply V1 rules**: Since comparison is EQUAL, both A and B increase by +1.
- **Update levels**: 
  - A: 9 + 1 = 10
  - B: 9 + 1 = 10
  - C and D remain unchanged: 9, 6
- **Validate**: All levels are non-negative.

## Cautions
- Only the assigned tanks (A/B for V1) are modified.
- Ensure the comparison is evaluated correctly (e.g., A > B = HIGH, A < B = LOW).
- Unverified cases (e.g., V3 HIGH) may require further data.

Current observations and environment feedback always override this skill.