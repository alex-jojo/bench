# Tank Level Prediction After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on comparative adjustments between connected tanks.

## Possible Strategies
1. Identify the valve's connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the left and right tanks using the provided comparison result (HIGH, EQUAL, LOW)
3. Apply the fixed adjustment rule for the comparison result to the left tank
4. Leave the right tank unchanged
5. Clamp all tank levels to ≥0

## Retrieved Lessons
- **adjust-left-tank-by-comparison**: The left tank of a connected pair is adjusted by ±1 based on comparison (HIGH: decrease, EQUAL: no change, LOW: increase). The right tank remains unchanged.
- **state-prediction-tk12-h16**: For V1 with EQUAL comparison, both tanks A and B remain unchanged. This aligns with the general rule that EQUAL comparisons result in no adjustment.
- **state-prediction-tk12-h04**: Only the left tank of the connected pair is modified, with the right tank remaining unaffected.

## Execution Checklist
- **Valve Identification**: V1 connects tanks A and B
- **Comparison Check**: Given comparison is EQUAL (A=1, B=1)
- **Adjustment Rule**: EQUAL comparison → no change to left tank (A)
- **Tank Updates**: 
  - A: 1 (unchanged)
  - B: 1 (unchanged)
  - C: 8 (not connected to V1)
  - D: 6 (not connected to V1)
- **Clamping**: All values are ≥0, no clamping needed

## Cautions
- Assumes the comparison result is accurate and applies to the connected pair
- Does not account for potential interactions with other valves (only V1 is opened)
- The EQUAL comparison rule explicitly states no changes occur to either tank in this case

Current observations and environment feedback always override this skill.