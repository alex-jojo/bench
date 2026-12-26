# Valve-Driven Tank State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a valve based on comparative tank levels and predefined valve effects.

## Possible Strategies
1. Identify the valve and its connected tanks (V2: B and C).
2. Compare the two connected tanks to determine the comparison result (HIGH, EQUAL, LOW).
3. Apply the valve's predefined effect based on the comparison:
   - **HIGH**: Increase the higher tank (B) by +1, leave the lower tank (C) unchanged.
   - **EQUAL**: Increase the second tank (C) by +1, leave the first tank (B) unchanged.
   - **LOW**: Decrease the lower tank (C) by -1, increase the higher tank (B) by +1.
4. Clamp all tank levels to zero if they drop below zero.
5. Update the tank levels accordingly.

## Retrieved Lessons
- **Valve-driven-tank-state-prediction-framework**: Defines the core logic for applying valve effects based on tank comparisons.
- **state-prediction-tk01-h11**: Confirms that for V2 (B and C), HIGH (B > C) results in +1 to B and 0 to C.
- **state-prediction-tk01-h02**: Validates that V2's HIGH effect is +1 to B and 0 to C.

## Execution Checklist
- **Identify valve**: V2 connects B and C.
- **Compare tanks**: B (6) > C (5) → HIGH.
- **Apply effect**: B increases by +1 → B = 7, C remains 5.
- **Clamp levels**: All levels are non-negative, so no changes needed.
- **Update levels**: Final levels [2, 7, 5, 9].

## Cautions
- Valve effects are strictly based on the comparison between its connected tanks.
- Tank levels are clamped to zero if they drop below zero.
- The comparison must be determined based on the current tank levels before the valve is opened.
- This skill assumes the valve's effect is as defined in the retrieved skills; no additional effects are applied.