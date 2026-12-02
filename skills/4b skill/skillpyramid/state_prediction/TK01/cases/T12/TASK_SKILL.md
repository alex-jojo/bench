# Valve-Driven Tank State Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels [A, B, C, D] after opening valve V3, which connects tanks C and D, based on the comparison between C and D.

## Possible Strategies
1. Identify valve V3's connected tanks (C and D).
2. Compare C and D to determine the comparison result (HIGH, EQUAL, LOW).
3. Apply V3's predefined effect based on the comparison:
   - **EQUAL**: Increase D by 1, leave C unchanged.
   - **LOW**: Decrease C by 1, increase D by 1.
   - **HIGH**: Increase C by 1, leave D unchanged.
4. Clamp all tank levels to zero if they drop below zero.
5. Update tank levels accordingly.

## Retrieved Lessons
- **EQUAL comparison for V3**: D increases by 1 (confirmed in "state-prediction-tk01-h11" and "state-prediction-tk01-h12").
- **Valve-specific effects**: V3 only affects C and D; other tanks remain unchanged.
- **Clamping**: All tank levels are clamped to zero if negative.

## Execution Checklist
- **Current tank levels**: [3, 8, 2, 2]
- **Valve**: V3 (connected to C and D)
- **Comparison**: EQUAL (C == D)
- **Apply effect**: D increases by 1 → D = 2 + 1 = 3
- **Resulting levels**: [3, 8, 2, 3]
- **Validate**: All levels ≥ 0, no untested rules applied.

## Cautions
- Assumes predefined valve effects are consistent with comparison states.
- Validates that tank indices match valve connections (C/D for V3).
- No other valves are active; only V3's effect is applied.