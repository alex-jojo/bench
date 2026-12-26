# Valve-Driven Tank State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of four tanks [A, B, C, D] after opening a valve (V1, V2, or V3) based on comparative tank levels (HIGH, EQUAL, LOW) and valve-specific rules.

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
- **V2 (B/C)**: When the comparison is HIGH (B > C), B increases by +1 (confirmed in trajectory H01 and H11).
- **Clamping**: All tank levels are clamped to zero if negative (per framework constraints).
- **Valve-Specific Effects**: Only the connected tanks are affected by the valve (per framework guardrails).

## Execution Checklist
- **Input Validation**: Confirm the active valve (V2) and comparison (HIGH).
- **Tank Identification**: V2 connects B (8) and C (3).
- **Comparison**: B (8) > C (3) → HIGH.
- **Apply Effect**: B increases by +1 → B = 9, C remains 3.
- **Clamp Levels**: All tanks [4, 9, 3, 7] are non-negative → no changes needed.
- **Output**: Final levels [4, 9, 3, 7].

## Cautions
- **Unresolved Cases**: V2's behavior for EQUAL or LOW comparisons is untested (per H11 and H01).
- **Clamping**: Always verify tank levels after applying effects.
- **Environment Feedback**: Current observation overrides any pre-defined rules if inconsistent.