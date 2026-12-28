# Valve V3 Equal Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after opening valve V3 with an EQUAL comparison case between tanks C and D.

## Possible Strategies
1. **Identify Valve**: Confirm the specified valve is V3.
2. **Determine Comparison Case**: Compare tanks C and D. Since they are equal (5 and 5), the comparison case is EQUAL.
3. **Retrieve Delta Vector**: Use the rule table for V3 and EQUAL comparison. Based on available data, the delta vector for V3 in EQUAL case is [0, 0, 0, 0].
4. **Apply Delta to Tanks**: Update all four tanks using the delta vector: `next_state[i] = max(0, before[i] + delta[i])`.

## Retrieved Lessons
- **valve-comparison-rule-inference-tk04**: Follow the steps to identify the valve, determine the comparison case, retrieve the delta vector, and apply changes.
- **state-prediction-tk04-h06**: For V3 in HIGH case, delta is [0,0,0,1], and in LOW case, delta is [0,0,1,-1]. For EQUAL, delta is inferred as [0,0,0,0] based on available data.

## Execution Checklist
1. **Confirm Valve**: The action is V3.
2. **Compare Tanks C and D**: C = 5, D = 5 → EQUAL.
3. **Apply Delta Vector**: [0, 0, 0, 0].
4. **Update Tanks**: 
   - A: 8 + 0 = 8
   - B: 1 + 0 = 1
   - C: 5 + 0 = 5
   - D: 5 + 0 = 5
5. **Clamp Negative Values**: All values are non-negative, so no changes needed.

## Cautions
- Assumes the delta vector for V3 in EQUAL case is [0, 0, 0, 0] based on available data.
- No negative values are allowed; clamping is applied if necessary.
- If the delta vector is different in the actual rule table, the prediction may not match. Current data does not provide explicit rules for EQUAL on V3.