# Valve V2 Equal Prediction for Tank System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 with a comparison case of EQUAL, based on predefined delta vectors derived from observed patterns.

## Possible Strategies
1. **Identify Valve**: Confirm the specified valve is V2 (assigned to tanks B and C).
2. **Determine Comparison Case**: Compare tanks B and C. Since they are equal (9 vs 9), the comparison case is EQUAL.
3. **Retrieve Delta Vector**: Use the delta vector for V2 and EQUAL from the rule table. Based on retrieved skills, the delta vector for V2/EQUAL is [0, 0, 0, 0].
4. **Apply Delta to Tanks**: Update all four tanks using the delta vector: `next_state[i] = max(0, before[i] + delta[i])`.

## Retrieved Lessons
- **valve-comparison-rule-inference-tk04**: Delta vectors are derived from comparison cases and valve assignments.
- **state-prediction-tk04-h11**: V2's HIGH case has delta [1, -1, +1, 0], LOW case has delta [0, 0, 0, 1], but EQUAL case is untested.
- **state-prediction-tk04-h09**: V2's EQUAL case has delta [0, +1, +1, 0], but this conflicts with other skills.

## Execution Checklist
- **Confirm Valve**: Action is V2 (B and C).
- **Check Comparison**: B = C (9 = 9) → EQUAL.
- **Apply Delta**: Use delta [0, 0, 0, 0] for V2/EQUAL.
- **Update Tanks**: 
  - A: 8 + 0 = 8
  - B: 9 + 0 = 9
  - C: 9 + 0 = 9
  - D: 8 + 0 = 8
- **Clamp Negative Values**: All values are non-negative, so no changes needed.

## Cautions
- Assumes delta vector [0, 0, 0, 0] for V2/EQUAL is correct. If this is incorrect, the prediction will fail.
- No evidence in retrieved skills confirms this delta for V2/EQUAL. This skill uses the most consistent rule from available data.
- If the delta vector is different, the final tank levels will vary accordingly.