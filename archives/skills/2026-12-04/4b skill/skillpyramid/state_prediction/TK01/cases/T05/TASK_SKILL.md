# Valve-Driven Tank State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve (V1, V2, or V3) based on the comparative state of its connected tanks before the valve operation.

## Possible Strategies
1. Identify the valve and its connected tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the two connected tanks to determine the comparison result (HIGH, EQUAL, LOW).
3. Apply the valve's predefined effect based on the comparison:
   - **HIGH**: Increase the higher tank by +1, leave the lower tank unchanged.
   - **EQUAL**: Increase the second tank by +1, leave the first tank unchanged.
   - **LOW**: Decrease the lower tank by -1, increase the higher tank by +1.
4. Clamp all tank levels to zero if they drop below zero.
5. Update the tank levels accordingly.

## Retrieved Lessons
- **Valve-driven-tank-state-prediction-framework**: Provides the core logic for comparing tanks and applying valve effects.
- **State-prediction-tk01-h11**: Confirms that for V3 (C/D) with a LOW comparison (C < D), the effect is -1 to C and +1 to D.
- **State-prediction-tk01-h01**: Validates that the effect for V3 in LOW comparison is consistent across multiple trajectories, though some edge cases show variability.

## Execution Checklist
- **Identify valve**: Confirm the active valve (V3 in this case).
- **Determine connected tanks**: V3 affects tanks C and D.
- **Compare levels**: Check if C (3) < D (8) → comparison is LOW.
- **Apply effect**: Decrease C by 1 (3 → 2), increase D by 1 (8 → 9).
- **Clamp levels**: All tanks remain non-negative, so no clamping is needed.
- **Output result**: Final levels [A, B, C, D] = [6, 4, 2, 9].

## Cautions
- Assumes fixed valve effects per comparison; may require adjustment if environmental feedback contradicts expected outcomes.
- Some trajectories show variability in effects for edge cases (e.g., V3 in LOW comparison), but the main rule applies here.
- Always verify results against observed outcomes if available.