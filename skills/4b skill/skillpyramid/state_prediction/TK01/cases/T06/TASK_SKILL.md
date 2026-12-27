# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specific valve based on comparison cases and fixed delta vectors.

## Possible Strategies
1. **Identify the Valve**: Determine which valve is being opened (V1: A/B, V2: B/C, V3: C/D).
2. **Determine Comparison Case**: Compare the assigned tanks before opening the valve (HIGH, EQUAL, or LOW).
3. **Retrieve Delta Vector**: Use predefined rules to get the delta vector for the valve and comparison case.
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector, clamping negative values to zero.
5. **Output Result**: Return the updated tank levels after processing the valve action.

## Retrieved Lessons
- **Valve Rules from Trajectory H16**: V2 (B/C) with LOW comparison uses delta [0, -1, +1, -1]. However, for HIGH comparison, the delta is [0, +1, 0, +1] (from trajectory H13).
- **Valve Rules from Trajectory H13**: V2 (B/C) with HIGH comparison uses delta [0, +1, 0, +1].
- **Valve Rules from Trajectory H01**: V2 (B/C) with HIGH comparison uses delta [0, +1, 0, +1].

## Execution Checklist
- **Identify Valve**: The action is "V2", which affects tanks B and C.
- **Compare Tanks**: B = 8, C = 3 → B > C → Comparison case is HIGH.
- **Apply Delta Vector**: Use delta [0, +1, 0, +1] for V2 with HIGH comparison.
- **Update Tanks**: 
  - A: 4 + 0 = 4
  - B: 8 + 1 = 9
  - C: 3 + 0 = 3
  - D: 7 + 1 = 8
- **Clamp Values**: All values are non-negative, so no changes needed.

## Cautions
- Delta vectors are strictly determined by the valve and comparison case, not tank identities.
- Updates apply simultaneously to all tanks, even if only two are involved.
- Negative values are clamped to zero, not allowed to go below zero.
- Conflicting rules in retrieved skills (e.g., H02 vs. H13) are resolved by prioritizing trajectory-specific evidence (H13).