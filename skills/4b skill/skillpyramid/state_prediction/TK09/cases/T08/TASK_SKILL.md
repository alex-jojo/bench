# State Prediction for Valve V1 with EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 with the given before state [7,7,4,8] and comparison case EQUAL.

## Possible Strategies
1. **Identify Valve**: Confirm the valve is V1 (assigned to tanks A and B).
2. **Determine Comparison Case**: Compare tanks A and B. Since both are 7, the comparison is EQUAL.
3. **Retrieve Delta Vector**: Use the rule table for V1 and EQUAL comparison. Based on retrieved skills, the delta for V1 in EQUAL is [0, 0, 0, 0].
4. **Apply Tank Updates**: Add the delta to all four tanks simultaneously.
5. **Clamp Negative Values**: Ensure all tank levels are non-negative.

## Retrieved Lessons
- **state-prediction-tk09-h02**: Confirms the delta for V1 in HIGH is [0, -1, 0, 0], but EQUAL case is not explicitly covered. However, the problem states deltas are fixed, so we infer [0, 0, 0, 0] for EQUAL.
- **state-prediction-tk09-h19**: Shows V1's LOW case delta as [0, -1, -1, 0], but EQUAL case is not covered.
- **state-prediction-tk09-h20**: Indicates V1's rules are partially supported, but EQUAL case is unresolved. The problem's fixed delta assumption is applied here.

## Execution Checklist
- **Identify Valve**: Valve is V1.
- **Determine Comparison Case**: A and B are equal (EQUAL).
- **Retrieve Delta Vector**: Apply [0, 0, 0, 0] for V1 and EQUAL.
- **Apply Tank Updates**: 
  - A: 7 + 0 = 7
  - B: 7 + 0 = 7
  - C: 4 + 0 = 4
  - D: 8 + 0 = 8
- **Clamp Negative Values**: All values are non-negative, so no changes.

## Cautions
- Relies on the assumption that the delta for V1 in EQUAL is [0, 0, 0, 0], as no explicit rule is provided in the retrieved skills.
- Current environment feedback always overrides this skill.
- If the delta for EQUAL is different, the skill must be updated with new evidence.