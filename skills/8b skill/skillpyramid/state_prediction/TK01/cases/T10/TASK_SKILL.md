# Valve Low Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when valve V1 is opened, applying standardized adjustments for LOW comparisons between connected tanks A and B.

## Possible Strategies
1. Verify comparison state between connected tanks A and B (left and right)
2. Apply valve-specific adjustment rules for LOW comparison (decrease left tank by 1, increase right tank by 1)
3. Calculate new levels with minimum zero constraint

## Retrieved Lessons
- Use standardized adjustment logic from valve-comparison-adjustment for LOW comparisons
- Apply V1's specific behavior for tanks A and B
- Ensure no tank level falls below zero through clamping

## Execution Checklist
- Confirm comparison type is LOW (left < right) between A and B
- Decrease tank A by 1 (minimum 0)
- Increase tank B by 1
- Maintain tanks C and D unchanged as only V1 is active
- Verify all levels are non-negative

## Cautions
- Only applies to V1 valve operations
- Assumes no other valves are active
- Clamping ensures no negative levels
- Valid for LOW comparison states only

Current observations and environment feedback always override this skill.