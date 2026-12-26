# Valve Action Prediction for V3 (LOW Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in tanks [A, B, C, D] after opening valve V3 when the comparison case between tanks C and D is LOW (C < D).

## Possible Strategies
1. Identify valve V3's assigned tanks (C and D).
2. Confirm the comparison case is LOW (C < D).
3. Apply the delta vector `[0, -1, +1, +1]` to all tanks.
4. Clamp negative values to zero.

## Retrieved Lessons
- From **state-prediction-tk05-h02**: V3's LOW case applies `[0, -1, +1, +1]` to tanks (e.g., [6,4,2,4] → [6,3,3,5]).
- From **valve-action-rules-based-on-comparisons**: Delta vectors are applied simultaneously to all tanks, with non-negative clamping.

## Execution Checklist
1. **Validate Valve Assignment**: Confirm V3 controls tanks C and D.
2. **Check Comparison Case**: Ensure C < D (given as LOW).
3. **Apply Delta Vector**: 
   - A: 2 + 0 = 2
   - B: 0 + (-1) = 0 (clamped from -1)
   - C: 6 + 1 = 7
   - D: 7 + 1 = 8
4. **Final Levels**: [2, 0, 7, 8]

## Cautions
- Assumes the provided delta vector for V3-LOW is accurate (validated by trajectory H02).
- Does not account for unobserved cases (e.g., V3-HIGH or V3-EQUAL).
- Negative levels are clamped to zero as per rules.

Current observations and environment feedback always override this skill.