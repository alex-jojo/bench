# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specific valve based on comparison cases and fixed delta vectors.

## Possible Strategies
1. Identify the valve (V1: A/B, V2: B/C, V3: C/D).
2. Determine the comparison case (HIGH, EQUAL, LOW) between the two tanks controlled by the valve.
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp negative values to zero.

## Retrieved Lessons
- **Valve V3 (C/D) in HIGH case**: Delta vector `[0, 0, +1, 0]` (from state-prediction-tk07-h15).
- **Delta vectors apply to all four tanks**, even if the valve is assigned to only two tanks.
- **Clamp negative values to zero** after applying deltas.

## Execution Checklist
1. **Identify the valve**: The action is "V3", which controls tanks C and D.
2. **Determine comparison case**: Compare C and D. Since C=8 and D=7, the comparison is HIGH.
3. **Retrieve delta vector**: For V3 in HIGH case, the delta vector is `[0, 0, +1, 0]`.
4. **Apply delta vector**:
   - A: 5 + 0 = 5
   - B: 0 + 0 = 0
   - C: 8 + 1 = 9
   - D: 7 + 0 = 7
5. **Clamp to zero**: All values are non-negative, so no changes are needed.

## Cautions
- Assumes the delta vector is correctly retrieved from the rule table.
- No negative values are allowed in the output.
- Conflicting rules in retrieved skills may require further verification.