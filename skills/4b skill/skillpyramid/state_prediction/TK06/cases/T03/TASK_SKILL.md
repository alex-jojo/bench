# Valve Delta Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve, applying fixed delta vectors based on tank comparisons.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Determine comparison case between assigned tanks
3. Apply fixed delta vector for valve and comparison case
4. Clamp negative values to zero

## Retrieved Lessons
- Valve V1's LOW comparison case uses delta [1,0,0,0]
- Valve V2's EQUAL comparison case uses delta [1,0,0,0]
- Valve V3's LOW comparison case uses delta [0,0,-1,+1]
- Delta vectors are applied simultaneously to all four tanks

## Execution Checklist
1. Confirm valve is V1 (assigned to tanks A/B)
2. Compare tanks A and B: 6 vs 6 → EQUAL
3. Apply V1's EQUAL case delta [0,0,0,0] (inferred from pattern)
4. Calculate new levels: 
   A: max(0, 6+0) = 6
   B: max(0, 6+0) = 6
   C: max(0, 6+0) = 6
   D: max(0, 1+0) = 1

## Cautions
- Delta vectors are fixed per valve and comparison case
- Use only the specified valve; other valves remain inactive
- Clamp negative values to zero
- Inconsistent rule patterns (e.g. V3's LOW case) may require manual verification
- Current observations and environment feedback always override this skill