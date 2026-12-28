# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specific valve based on comparison cases and predefined delta vectors.

## Possible Strategies
1. Identify the target valve (V1: A/B, V2: B/C, V3: C/D)
2. Compare the two tanks controlled by the valve to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for the valve and comparison case from established rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- **Valve V3 (C/D) in LOW (C < D)**: Delta vector [0, -1, 0, 0] (from trajectory H20)
- **Delta application**: All four tanks are updated simultaneously, even if the valve affects only two tanks
- **Clamping**: Negative values are set to zero after applying deltas

## Execution Checklist
1. **Identify valve**: Confirm the specified valve is V3 (controls C and D)
2. **Compare tanks**: Check C (8) and D (9) → C < D → comparison case is LOW
3. **Retrieve delta vector**: Use [0, -1, 0, 0] for V3 in LOW case
4. **Apply delta**: 
   - A: 6 + 0 = 6
   - B: 5 + (-1) = 4
   - C: 8 + 0 = 8
   - D: 9 + 0 = 9
5. **Clamp values**: All values are non-negative, so no changes needed

## Cautions
- Delta vectors depend on specific trajectory rules; clamp values to zero after applying changes
- Unresolved cases (e.g., V3 in LOW) may require further evidence
- Always verify delta vectors against observed trajectories when possible
- This skill assumes the provided comparison case is valid for the valve