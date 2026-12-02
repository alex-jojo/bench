# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison of its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A & B, V2: B & C, V3: C & D).
2. Evaluate the comparison between the assigned tanks (HIGH, EQUAL, LOW).
3. Apply the valve's effect based on the comparison result using pre-defined rules.
4. Calculate new tank levels with clamping to zero or higher.

## Retrieved Lessons
- **V1 (A & B):** When A = B (EQUAL), C decreases by 1 (as observed in trajectory H02).
- **V1 (A & B):** When A > B (HIGH), B decreases by 1, C increases by 1, D increases by 1 (as observed in trajectory H05).
- **V2 (B & C):** When B < C (LOW), D increases by 1 (as observed in trajectory H08).
- **V3 (C & D):** When C > D (HIGH), C increases by 1 (as observed in trajectory H08).

## Execution Checklist
1. **Identify Valve and Assigned Tanks:** Confirm the valve (V1) and its assigned tanks (A & B).
2. **Evaluate Comparison:** Compare A and B. In this case, A = B (EQUAL).
3. **Apply Valve Effect:** For EQUAL comparison, C decreases by 1.
4. **Calculate New Levels:** 
   - A: 8 (unchanged)
   - B: 8 (unchanged)
   - C: 2 - 1 = 1
   - D: 5 (unchanged)
5. **Clamp Values:** Ensure all levels are nonnegative (already satisfied).

## Cautions
- Ensure the comparison is evaluated between the correct tanks.
- Verify the effect rules are applied exactly once.
- Clamp values to zero if they go below zero.
- If the comparison result is not explicitly defined in the retrieved skills, use the most consistent rule from the trajectory data.