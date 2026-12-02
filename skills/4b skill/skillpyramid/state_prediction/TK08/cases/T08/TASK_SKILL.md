# Valve Effect Prediction for Tank 08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve (V1, V2, or V3) based on the comparison between its assigned tanks.

## Possible Strategies
1. **Identify Valve and Comparison**: Determine which valve is active and the comparison state (LOW, EQUAL, HIGH) between its assigned tanks.
2. **Apply Valve Effect**: Use fixed four-tank changes based on the comparison state and valve-specific rules.
3. **Simultaneous Changes**: Apply all tank modifications at once, clamping negative values to zero.

## Retrieved Lessons
- **V2 (B-C) with LOW comparison**: B decreases by 1, C increases by 1 (from state-prediction-tk08-h20).
- **Valve-specific rules**: Changes are applied to only the valve's assigned tanks (B-C for V2), with no effect on A or D.

## Execution Checklist
1. **Verify Valve and Comparison**: Confirm the active valve (V2) and comparison state (LOW) between B (7) and C (8).
2. **Apply V2 Effect**: 
   - B (7) decreases by 1 → 6
   - C (8) increases by 1 → 9
   - A and D remain unchanged.
3. **Clamp Negative Values**: Ensure all levels are nonnegative (no negative values in this case).
4. **Output Result**: Final levels [A, B, C, D] = [9, 6, 9, 8].

## Cautions
- Assumes fixed delta rules are consistent across comparisons; validate comparison state before applying effects.
- Unresolved cases (e.g., V2 in EQUAL/LOW) require further evidence.
- If the comparison state is not explicitly defined in the retrieved rules, use the most relevant skill (e.g., state-prediction-tk08-h20 for V2).