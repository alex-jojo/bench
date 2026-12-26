# Valve-Driven Tank Level Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3, based on the comparison between tanks C and D before opening.

## Possible Strategies
1. Identify the tanks affected by V3 (C and D)
2. Compare the levels of C and D to determine the comparison result (HIGH, EQUAL, LOW)
3. Apply the fixed effect for V3 based on the comparison result:
   - If C > D (HIGH): C decreases by 1, D increases by 1
   - If C < D (LOW): C increases by 1, D decreases by 1
   - If C = D (EQUAL): No change
4. Update all tank levels simultaneously, clamping to zero if negative

## Retrieved Lessons
- **Valve-driven-tank-level-prediction**: Valve effects are strictly determined by the comparison between assigned tanks (C and D for V3)
- **State-prediction-tk06-h19**: V3's HIGH effect (C > D) consistently decreases C by 1 and increases D by 1
- **State-prediction-tk06-h14**: V3's effect is strictly limited to C and D, with no influence on A or B

## Execution Checklist
- Verify the active valve is V3
- Compare current levels of C (7) and D (5): C > D → HIGH
- Apply V3 effect: C = 7-1 = 6, D = 5+1 = 6
- Leave A (1) and B (5) unchanged
- Confirm all levels are non-negative (no clamping needed)

## Cautions
- Only V3 is active; other valves (V1, V2) have no effect
- Comparison must be between tanks C and D for V3
- If tanks reach zero during updates, clamp to zero
- Discrepancies in observed trajectories may indicate edge cases or data inconsistencies