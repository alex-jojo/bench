# Predict Valve V2 Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after opening valve V2 with a HIGH comparison case, given initial tank levels and valve assignment rules.

## Possible Strategies
1. Identify valve V2 as the active valve.
2. Compare tanks B and C to determine the comparison case (HIGH, EQUAL, or LOW).
3. Retrieve the delta vector for V2's HIGH case from validated rules.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp negative values to zero.

## Retrieved Lessons
- **V2 HIGH case delta**: [0, +1, -1, 0] (from state-prediction-tk09-h04, where B > C triggers B increase and C decrease).
- **Comparison logic**: HIGH means B > C; in this case, B=8, C=0 → HIGH.
- **Delta application**: Changes apply to all tanks simultaneously, with clamping to zero.

## Execution Checklist
1. Confirm valve is V2.
2. Compare B (8) and C (0): B > C → HIGH.
3. Apply delta [0, +1, -1, 0]:
   - A: 8 + 0 = 8
   - B: 8 + 1 = 9
   - C: 0 + (-1) = -1 → clamped to 0
   - D: 9 + 0 = 9
4. Final levels: [8, 9, 0, 9].

## Cautions
- Ensure delta vector matches valve's assigned tanks (B and C).
- Verify comparison is between correct pairs (B vs C for V2).
- Clamp values to zero if negative.
- Ambiguities in rule consistency (e.g., V2 HIGH delta) require validation against multiple trajectories.