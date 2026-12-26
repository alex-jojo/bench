# Predict Water Levels After Valve V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of all four tanks after opening valve V1 based on the comparison result between tanks A and B.

## Possible Strategies
1. Determine the comparison result (HIGH/EQUAL/LOW) between tanks A and B.
2. Apply the valve's fixed four-tank change based on the comparison.
3. Clamp all tank levels to zero if negative.

## Retrieved Lessons
- **valve-effects-based-on-tank-comparisons**: Valve effects are determined by the comparison between assigned tanks. For V1 (A-B), EQUAL comparison results in B decreasing by 1.
- **state-prediction-tk10-h13**: Valve V1's effect for EQUAL comparison is [0, -1, 0, 0], meaning B decreases by 1 while others remain unchanged.

## Execution Checklist
1. **Determine Comparison**: Check if A equals B (EQUAL) as per the input.
2. **Apply Valve Effect**: 
   - For EQUAL comparison, decrease B by 1.
   - Apply changes to all four tanks simultaneously.
3. **Clamp Values**: Ensure no tank level is below zero.
4. **Output Result**: Return the new levels [A', B', C', D'].

## Cautions
- Assumes the comparison result is accurate and that valve effects are fixed per comparison case.
- Does not handle invalid input states (e.g., negative values before operation).
- If the comparison result differs from the input, the skill cannot adjust and relies on the input's accuracy.

Current observations and environment feedback always override this skill.