# Valve V2 Low Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after opening valve V2 in the LOW comparison case, using fixed delta vectors based on tank comparisons.

## Possible Strategies
1. Identify the active valve (V2) and its assigned tanks (B and C).
2. Compare the levels of B and C to determine the comparison case (LOW, EQUAL, or HIGH).
3. Retrieve the delta vector for V2 in the LOW case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if necessary.

## Retrieved Lessons
- **valve-delta-rule-inference**: Maps comparison cases to delta vectors for each valve.
- **state-prediction-tk06-h05**: Confirms that for V2 in the LOW case, the delta vector is [1, 0, -1, -1].

## Execution Checklist
1. **Confirm Valve**: Identify that the active valve is V2 (assigned to tanks B and C).
2. **Determine Comparison Case**: Compare B (5) and C (7). Since 5 < 7, the comparison case is LOW.
3. **Retrieve Delta Vector**: For V2 in the LOW case, the delta vector is [1, 0, -1, -1].
4. **Apply Delta Vector**:
   - A: max(0, 3 + 1) = 4
   - B: max(0, 5 + 0) = 5
   - C: max(0, 7 + (-1)) = 6
   - D: max(0, 3 + (-1)) = 2
5. **Output Final State**: [4, 5, 6, 2]

## Cautions
- Assumes consistent delta rules based on retrieved skills. If real-world data shows inconsistencies, adjust the delta vector accordingly.
- The delta vector for V2 in the LOW case is derived from observed examples (e.g., step 1 in state-prediction-tk06-h05), but may conflict with other rules in some cases.
- Always verify the delta vector against the current environment feedback if discrepancies arise.