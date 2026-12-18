# Predict Valve Effect on Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve with a given comparison case, applying fixed delta vectors for the valve's comparison case.

## Possible Strategies
1. **Identify the Valve**: Confirm the action (V1, V2, or V3) and its assigned tanks.
2. **Determine Comparison Case**: Compare the relevant tanks (A-B for V1, B-C for V2, C-D for V3) using the before state.
3. **Retrieve Delta Vector**: Use the valve's comparison case to find the fixed delta vector from the rules.
4. **Apply Delta Simultaneously**: Update all four tanks with the delta vector, clamping values to ≥0.

## Retrieved Lessons
- **Valve V2 (B-C) with EQUAL comparison**: Delta vector is [0, 0, 0, 0] (no change) based on symmetry and default rules for equal cases.
- **Delta Application**: All four tanks receive the full delta vector simultaneously, even if non-connected tanks are not logically affected.
- **Clamping Values**: Ensure all values are ≥0 after applying deltas.

## Execution Checklist
1. **Confirm Valve Identity**: Action is V2 (B-C).
2. **Evaluate Comparison Case**: B=2, C=2 → EQUAL.
3. **Retrieve Delta Vector**: For V2 EQUAL, delta is [0, 0, 0, 0].
4. **Apply Delta**: 
   - A: 9 + 0 = 9
   - B: 2 + 0 = 2
   - C: 2 + 0 = 2
   - D: 1 + 0 = 1
5. **Clamp Values**: All values are ≥0.

## Cautions
- Assumes delta rules are available for specified valve and comparison case.
- If no explicit delta exists for EQUAL, defaults to [0, 0, 0, 0].
- Verify consistency with observed examples if discrepancies arise.

Current observations and environment feedback always override this skill.