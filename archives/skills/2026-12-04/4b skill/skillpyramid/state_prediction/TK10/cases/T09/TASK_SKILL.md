# Valve Effects Based on Comparison (TK10)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve based on the comparison between its assigned tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Evaluate the comparison state (HIGH, EQUAL, LOW) between the valve's assigned tanks
3. Apply the pre-defined effect for the comparison result
4. Clamp all tank levels to zero if negative

## Retrieved Lessons
- **V2 (B-C) HIGH effect**: [ +1, -1, 0, -1 ] (confirmed in multiple trajectories)
- **Clamping rule**: Negative values are set to zero
- **Simultaneous changes**: All tank changes occur at once

## Execution Checklist
1. Confirm valve is V2 (B-C)
2. Compare B (7) and C (2): B > C → HIGH
3. Apply V2 HIGH effect: [ +1, -1, 0, -1 ]
4. Calculate new levels:
   - A: 8 + 1 = 9
   - B: 7 - 1 = 6
   - C: 2 + 0 = 2
   - D: 0 - 1 = -1 → 0
5. Verify all values are non-negative

## Cautions
- Assumes consistent valve effect definitions across trajectories
- Requires accurate comparison state evaluation
- No subsequent valve activations
- Conflicting data in some trajectories may indicate incomplete rules
- Always verify results against the problem's fixed-change premise