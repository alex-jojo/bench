# Valve Effect Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after opening valve V3 based on the comparison between tanks C and D.

## Possible Strategies
1. Determine the comparison result (HIGH, EQUAL, or LOW) between tanks C and D.
2. Apply the valve's effect based on the comparison result using established rules.
3. Update the tank levels simultaneously and clamp negative values to zero.

## Retrieved Lessons
- **state-prediction-tk02-h14**: For V3, when C < D (LOW), C decreases by 1. For other comparisons (EQUAL, HIGH), no specific rules are provided, but inferred from other skills.
- **state-prediction-tk02-h18**: For V3, if C = D (EQUAL) or C < D (LOW), C decreases by 1. If C > D (HIGH), D increases by 1.

## Execution Checklist
1. **Compare tanks C and D**: 
   - Current levels: C = 9, D = 9 → **EQUAL**.
2. **Apply V3 effect for EQUAL comparison**:
   - According to state-prediction-tk02-h18, when C = D (EQUAL), C decreases by 1.
3. **Update tank levels**:
   - A remains 2.
   - B remains 8.
   - C = 9 - 1 = 8.
   - D remains 9.
4. **Clamp negative values**: All levels are non-negative, so no changes needed.
5. **Final result**: [2, 8, 8, 9].

## Cautions
- Ensure the comparison is correctly evaluated before applying the valve's effect.
- Verify that the tank levels do not go below zero.
- If the comparison is not explicitly covered by retrieved skills, use the most relevant rule from the provided data.
- Current observations and environment feedback always override this skill.