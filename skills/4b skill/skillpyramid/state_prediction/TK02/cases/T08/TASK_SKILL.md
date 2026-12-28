# Valve V3 Equal Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 with an EQUAL comparison between tanks C and D.

## Possible Strategies
1. Identify the specified valve (V3).
2. Compare tanks C and D to determine the comparison case (EQUAL).
3. Retrieve the delta vector for V3 in the EQUAL case from the rule table.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any resulting negative values to zero.

## Retrieved Lessons
- **V3 (C/D) EQUAL case**: Based on trajectory H01, the delta vector is [-1, -1, +1, 0] when C and D are equal. This rule is derived from step 3 in H01 where C and D are equal (9 and 9), leading to a delta of [-1, -1, +1, 0].

## Execution Checklist
1. **Confirm Valve**: The action is explicitly V3.
2. **Compare Tanks C and D**: Initial levels [9, 9] → EQUAL.
3. **Apply Delta Vector**: Use [-1, -1, +1, 0] for V3 EQUAL case.
4. **Update Tanks**:
   - A: max(0, 2 - 1) = 1
   - B: max(0, 8 - 1) = 7
   - C: max(0, 9 + 1) = 10
   - D: max(0, 9 + 0) = 9
5. **Final Result**: [1, 7, 10, 9]

## Cautions
- Requires access to the valve rule table for accurate delta retrieval.
- Delta values are fixed per comparison case, so inconsistencies in retrieved skills may indicate errors or untested scenarios.
- Always verify the delta vector against the provided trajectory or rule table.