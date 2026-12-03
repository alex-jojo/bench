# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on comparative adjustments between connected tanks.

## Possible Strategies
1. Identify the valve's connected tank pair (V2 connects B and C)
2. Evaluate the comparison between connected tanks (B=3 vs C=4 = LOW)
3. Apply the fixed adjustment rule for LOW comparison: increase left tank (B) by 1
4. Calculate new levels with clamping to zero

## Retrieved Lessons
- The left tank of the connected pair is adjusted by ±1 based on comparison:
  - LOW (left < right): increase left tank by 1
  - EQUAL: no change
  - HIGH (left > right): decrease left tank by 1
- The right tank remains unchanged
- Levels cannot drop below zero

## Execution Checklist
- Verify the valve is V2 (connects B and C)
- Confirm comparison is LOW (B=3 < C=4)
- Increase B by 1 (3 → 4)
- Leave C unchanged (remains 4)
- Ensure A and D remain at 4 and 4 respectively
- Clamp all values to ≥0 (no changes needed)

## Cautions
- Ensure simultaneous adjustments for all connected tanks
- Verify comparison direction (LOW means left < right)
- No cascading effects beyond the connected pair
- Always clamp negative values to zero

Current observations and environment feedback always override this skill.