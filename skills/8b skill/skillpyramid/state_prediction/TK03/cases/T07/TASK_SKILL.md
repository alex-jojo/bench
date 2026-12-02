# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specified valve (V1, V2, or V3) based on pre-valve comparison (HIGH, EQUAL, LOW) using deterministic adjustment rules.

## Possible Strategies
1. Identify the valve action (V1, V2, or V3) and its assigned tanks.
2. Compare the levels of the assigned tanks to determine the comparison state (HIGH, EQUAL, LOW).
3. Apply the fixed four-tank changes based on the valve's comparison state using the shared adjustment logic.
4. Clamp any negative levels to zero.

## Retrieved Lessons
- **Valve-comparison-adjustment**: Applies deterministic changes for each comparison state (HIGH, EQUAL, LOW) across all valves.
- **State-prediction-tk03-h05**: Confirms that V1's LOW comparison increases B and decreases A.
- **State-prediction-tk03-h01**: Ensures simultaneous adjustments and clamping of negative values to zero.

## Execution Checklist
1. **Verify Comparison**: Confirm A < B (LOW) for V1 with initial levels [4, 10, 1, 4].
2. **Apply Adjustments**:
   - **A**: Increase by 1 (4 → 5)
   - **B**: Decrease by 1 (10 → 9)
   - **C and D**: Remain unchanged (1 and 4)
3. **Clamp Levels**: Ensure all levels are non-negative (already satisfied).
4. **Output Result**: Final levels [5, 9, 1, 4].

## Cautions
- Assumes the comparison classification is accurate.
- Requires simultaneous adjustments for all tanks.
- Clamps negative values to zero if necessary.