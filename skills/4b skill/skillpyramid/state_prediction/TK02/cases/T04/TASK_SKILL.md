# Valve Effect Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3, based on the comparison between tanks C and D.

## Possible Strategies
1. Identify the tanks controlled by V3 (C and D).
2. Compare the levels of C and D to determine the comparison result (HIGH, EQUAL, or LOW).
3. Apply the specific effect of V3 based on the comparison result.
4. Update all four tanks with the changes from the valve operation.
5. Clamp any resulting tank levels to zero if they become negative.

## Retrieved Lessons
- **state-prediction-tk02-h14**: V3's effect when C < D (LOW) is C decreases by 1.
- **valve-comparison-pattern**: Generalized logic for applying valve effects based on tank comparisons.
- **state-prediction-tk02-h13**: V3's effect when C > D (HIGH) is D increases by 1.

## Execution Checklist
1. **Identify Valve Control**: Confirm V3 controls tanks C and D.
2. **Compare Tanks C and D**: 
   - If C > D (HIGH): D increases by 1.
   - If C = D (EQUAL): D increases by 1.
   - If C < D (LOW): C decreases by 1.
3. **Apply Changes**:
   - Only tanks C and D are affected by V3.
   - All changes occur simultaneously.
4. **Clamp Values**: Ensure no tank level drops below zero.
5. **Output Result**: Return the updated levels [A, B, C, D].

## Cautions
- Ensure the comparison between C and D is evaluated correctly.
- Avoid assuming effects for unknown comparison cases (e.g., EQUAL).
- Verify that only the tanks controlled by the active valve are modified.
- Current environment feedback always overrides this skill.