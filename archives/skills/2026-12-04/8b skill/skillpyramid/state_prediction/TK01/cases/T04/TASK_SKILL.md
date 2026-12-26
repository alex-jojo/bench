# Valve High Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V1 when the initial comparison between tanks A and B is HIGH.

## Possible Strategies
1. Verify the initial comparison state between A and B (left > right)
2. Apply V1's fixed adjustment rules for HIGH comparisons (increase left tank by 1)
3. Ensure simultaneous application of all changes
4. Clamp negative values to zero

## Retrieved Lessons
- Use standardized adjustment logic from valve-comparison-adjustment for HIGH comparisons
- Only affect tanks connected to V1 (A and B)
- Maintain simultaneous changes for all connected tanks
- Clamp values to ensure non-negative results

## Execution Checklist
- Verify initial levels: A=10, B=6, C=4, D=8
- Confirm comparison: A (10) > B (6) = HIGH
- Apply adjustment: Increase A by 1 (10 → 11), B remains 6
- Maintain C and D unchanged (4, 8)
- Clamp values (none needed in this case)
- Output final levels: [11, 6, 4, 8]

## Cautions
- Ensure only V1's adjustment logic is applied
- Verify simultaneous changes for connected tanks
- Confirm zero clamping for all tanks
- No other valves are active

Current observations and environment feedback always override this skill.