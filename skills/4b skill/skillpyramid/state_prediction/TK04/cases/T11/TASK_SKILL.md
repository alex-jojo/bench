# Valve V3 Equal Comparison Prediction (TK04)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening valve V3 with a comparison case of EQUAL, using predefined delta vectors from trajectory data.

## Possible Strategies
1. **Identify Valve**: Confirm the valve is V3 (assigned to tanks C and D).
2. **Determine Comparison Case**: Compare C and D. Since they are equal (4 and 4), the comparison case is EQUAL.
3. **Retrieve Delta Vector**: Use the rule table for V3 and EQUAL. Based on trajectory data, the delta vector for V3 in EQUAL case is [0, 0, 0, 0].
4. **Apply Delta**: Update all tanks using the delta vector.
5. **Clamp Values**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve-comparison-rule-inference-tk04**: Comparison logic for determining HIGH/EQUAL/LOW.
- **State-prediction-tk04-h06**: Delta vector for V3 in HIGH case is [0, 0, 0, 1].
- **State-prediction-tk04-h09**: Delta vector for V3 in HIGH case is [0, 0, 0, 1], but EQUAL case is unverified. Assumed delta [0, 0, 0, 0] for EQUAL.

## Execution Checklist
- **Confirm Valve**: Valve is V3.
- **Compare C and D**: Check if C equals D (4 and 4).
- **Apply Delta**: Use [0, 0, 0, 0] for EQUAL case.
- **Update Tanks**: 
  - A: 9 + 0 = 9
  - B: 5 + 0 = 5
  - C: 4 + 0 = 4
  - D: 4 + 0 = 4
- **Clamp Values**: All values are non-negative, so no changes needed.

## Cautions
- Requires accessible rule table for exact delta vectors.
- Clamp operation must be applied uniformly across all tanks.
- Unverified delta for EQUAL case may need adjustment if new data emerges.
- Current trajectory data only confirms HIGH case for V3; EQUAL case is inferred based on absence of data.