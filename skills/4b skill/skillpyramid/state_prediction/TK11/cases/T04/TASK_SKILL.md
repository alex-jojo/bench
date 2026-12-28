# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specific valve based on comparison cases and predefined delta vectors.

## Possible Strategies
1. Identify the valve (V1: A/B, V2: B/C, V3: C/D).
2. Determine the comparison case (EQUAL, HIGH, LOW) between the assigned tanks.
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve Assignments**: V1 (A/B), V2 (B/C), V3 (C/D).
- **Delta Vectors**: 
  - For V3 in EQUAL case: [0, 0, +1, -1] (from state-prediction-tk11-h09).
  - Other cases require verification from the rule table.

## Execution Checklist
- **Identify Valve**: Confirm the active valve is V3.
- **Determine Comparison Case**: Check if C and D are equal (EQUAL).
- **Apply Delta Vector**: Use [0, 0, +1, -1] for V3 EQUAL.
- **Update Tanks**: 
  - A: 9 + 0 = 9
  - B: 6 + 0 = 6
  - C: 6 + 1 = 7
  - D: 6 - 1 = 5
- **Clamp Values**: All values are non-negative, so no changes needed.

## Cautions
- Delta vectors may affect non-assigned tanks based on the rule table.
- Ensure the comparison case is correctly evaluated before applying the delta.
- Verify delta vectors from the rule table for untested cases.