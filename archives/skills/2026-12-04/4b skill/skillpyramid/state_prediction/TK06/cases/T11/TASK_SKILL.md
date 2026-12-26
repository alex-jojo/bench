# Valve-Effect Prediction for Tank System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on pre-opening comparisons and fixed valve effects.

## Possible Strategies
1. **Evaluate Pre-Opening Comparison**: Determine the relationship between the assigned tanks of the active valve (HIGH, EQUAL, or LOW).
2. **Apply Valve Effect**: Use the fixed changes for the valve based on the comparison:
   - **V1 (A & B)**: Adjust A/B based on A vs. B.
   - **V2 (B & C)**: Adjust B/C based on B vs. C.
   - **V3 (C & D)**: Adjust C/D based on C vs. D.
3. **Update Tank Levels**: Apply changes simultaneously to affected tanks, clamping negative values to zero.

## Retrieved Lessons
- **Valve-Driven Tank Level Adjustments**: V3 (C & D) decreases C by 1 and increases D by 1 when C > D (HIGH).
- **Valve Effects Based on Comparison**: V3's HIGH effect (C > D) triggers C-1, D+1.
- **State-prediction-tk06-h15**: Confirms that valve effects are strictly determined by assigned tank comparisons.

## Execution Checklist
- **Step 1**: Compare assigned tanks (C=8, D=4) → C > D (HIGH).
- **Step 2**: Apply V3 effect: C decreases by 1 (8 → 7), D increases by 1 (4 → 5).
- **Step 3**: Leave A and B unchanged (5, 1).
- **Step 4**: Clamp all values to zero if negative (no changes needed here).

## Cautions
- Ensure comparison is evaluated between correct tanks (C and D for V3).
- Verify valve effects are applied simultaneously to all affected tanks.
- Clamp negative values to zero after all changes.
- Resolve inconsistencies in unresolved cases (e.g., V3's LOW effect in some trajectories).

Current observations and environment feedback always override this skill.