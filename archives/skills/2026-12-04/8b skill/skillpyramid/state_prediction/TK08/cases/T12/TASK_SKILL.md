# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when a valve opens based on comparisons between connected tanks. Each valve (V1-V3) has fixed adjustments for LOW, EQUAL, and HIGH comparisons.

## Possible Strategies
1. Identify the valve's connected tanks (V3 connects C and D)
2. Verify the comparison between C and D is EQUAL
3. Apply V3's EQUAL comparison rule: no change to tanks C and D
4. Clamp negative values to zero (not needed in this case)

## Retrieved Lessons
- valve-comparison-effects: For V3, EQUAL comparison results in no level changes for tanks C and D

## Execution Checklist
- Confirm the valve action is V3
- Verify the comparison result is EQUAL
- Apply the rule: no change to tanks C and D
- Ensure all levels remain nonnegative (already satisfied)

## Cautions
- Assumes the comparison logic is correctly applied to the right tanks
- Requires valid pre-defined valve rules for V3
- No changes occur for EQUAL comparisons with V3

Current observations and environment feedback always override this skill.