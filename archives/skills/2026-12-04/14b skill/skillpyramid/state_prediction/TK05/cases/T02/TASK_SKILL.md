# Valve Action Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specific valve, based on the comparison state between the valve's connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the connected tanks to determine if they are HIGH, EQUAL, or LOW
3. Apply the predefined delta pattern for the valve-comparison pair
4. Clamp any negative values to zero

## Retrieved Lessons
- From `valve-action-comparison-based`: Valve-specific delta patterns depend on the comparison state between connected tanks. For V2 EQUAL, the pattern is A-1, C+1, D-1.
- From `state-prediction-tk05-h06`: Confirms V2 EQUAL case results in A-1, C+1, D-1.
- From `state-prediction-tk05-h08`: Tank comparisons must be explicitly checked before applying any delta.

## Execution Checklist
1. Verify the valve action is V2 (connected to B and C)
2. Check that B and C levels are EQUAL (4 == 4 in this case)
3. Apply the V2 EQUAL delta pattern:
   - A: 3 - 1 = 2
   - B: 4 (unchanged)
   - C: 4 + 1 = 5
   - D: 8 - 1 = 7
4. Clamp any negative values to zero (not needed here)
5. Return final levels [2, 4, 5, 7]

## Cautions
- Only the specified valve (V2) is opened; other valves remain inactive.
- The delta patterns are fixed per valve-comparison pair but must be verified against observed rules.
- Negative levels must be explicitly clamped to zero, even if not shown in this example.

Current observations and environment feedback always override this skill.