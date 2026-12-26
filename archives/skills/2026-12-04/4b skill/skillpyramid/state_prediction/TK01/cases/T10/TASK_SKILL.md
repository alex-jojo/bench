# Valve-Driven Tank State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve (V1, V2, or V3) based on comparative tank states and predefined valve effects.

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
- **V1 (A/B)**: For **LOW** (A < B), A decreases by 1, B increases by 1 (confirmed in trajectory H11).
- **Valve effects are applied only to connected tanks** (e.g., V1 affects only A/B, not C/D).
- **Comparison is determined before valve operation** (e.g., A/B levels at [0,1] yield LOW).

## Execution Checklist
- **Step 1**: Confirm valve is V1 (connected to A/B).
- **Step 2**: Compare A (0) and B (1): A < B → **LOW**.
- **Step 3**: Apply V1's LOW effect:
  - A: 0 - 1 = -1 → clamped to 0.
  - B: 1 + 1 = 2.
- **Step 4**: C and D remain unchanged (5 and 8).
- **Step 5**: Final levels: [0, 2, 5, 8].

## Cautions
- Valve effects are strictly based on connected tanks; do not alter unrelated tanks.
- Comparison results must be calculated using the tank levels **before** the valve is opened.
- Clamp all tank levels to zero if negative.
- Trajectory H11 confirms V1's LOW effect (A-1, B+1) for this scenario.