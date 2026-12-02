# Valve-Driven Tank Level Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2, given the initial levels and comparison result.

## Possible Strategies
1. Identify the target tanks for V2 (B and C)
2. Evaluate the pre-open comparison between B and C
3. Apply V2's effect based on the comparison (LOW means B < C)
4. Update tank levels according to the valve's fixed effect
5. Clamp negative values to zero

## Retrieved Lessons
- **Valve Effects Based on Comparison** (state-prediction-tk06-h19): When V2 is active and the comparison is LOW (B < C), C decreases by 1 while B remains unchanged.
- **Valve-Driven Tank Level Adjustments** (state-prediction-tk06-h15): V2 affects B and C based on their comparison, with specific rules for LOW, EQUAL, and HIGH states.
- **Valve Effects Based on Comparison** (state-prediction-tk06-h14): For V2 LOW (B < C), the effect is C decreases by 1, B remains the same.

## Execution Checklist
- **Current Tank Levels**: [3, 5, 7, 3]
- **Active Valve**: V2
- **Comparison Result**: LOW (B < C)
- **Apply V2 Effect**:
  - Since B (5) < C (7), C decreases by 1 → C = 6
  - B remains unchanged → B = 5
  - A and D remain unchanged → A = 3, D = 3
- **Final Levels**: [3, 5, 6, 3]

## Cautions
- Ensure only V2 is active; other valves (V1, V3) have no effect
- Maintain simultaneous tank updates
- Clamp negative values to zero if necessary
- Verify that the comparison result (LOW) is correctly applied to B and C
- Cross-check with retrieved skills for consistency in valve effects