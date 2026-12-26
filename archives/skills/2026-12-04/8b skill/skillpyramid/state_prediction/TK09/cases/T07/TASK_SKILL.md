# Valve Comparison Effect Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve based on the comparison between its connected tanks.

## Possible Strategies
1. Verify the comparison state between the valve's connected tanks (B and C for V2)
2. Apply V2's EQUAL comparison modification rules
3. Calculate simultaneous level changes for all four tanks
4. Clamp all tank levels to zero if negative

## Retrieved Lessons
- Valve V2 (B & C) has no level changes when comparison is EQUAL
- All changes apply simultaneously to affected tanks
- Tank levels cannot go below zero

## Execution Checklist
- Confirm B and C levels are equal (9 and 9)
- Apply V2's EQUAL rule: No changes to any tanks
- Verify all levels remain [4, 9, 9, 6]
- Ensure no negative values (already satisfied)

## Cautions
- Assumes the retrieved rules are complete and accurate
- Requires exact comparison state matching (EQUAL in this case)
- No changes occur for EQUAL comparisons with V2

Current observations and environment feedback always override this skill.