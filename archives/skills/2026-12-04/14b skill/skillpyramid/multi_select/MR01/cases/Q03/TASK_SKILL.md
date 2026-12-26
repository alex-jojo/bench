# Meeting Room Breakout & Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration for breakout groups and presentations based on booking attributes

## Possible Strategies
1. Activate devices required for breakout groups (a, b) and presentations (e)
2. Deactivate devices not needed for current setup (d, x, y)
3. Verify all devices match target configuration before confirming readiness

## Retrieved Lessons
- Breakout groups require devices `a` and `b` to be on (R01, R07)
- Presentation may require device `e` to remain on (R09)
- Devices `x` and `y` should be off when breakout groups are active (R07, R20)
- Device `d` may need to be turned off for breakout groups (R01)

## Execution Checklist
1. Confirm current on-list: [a, b, d, e]
2. Turn off device `d` (not required for breakout/presentation)
3. Verify devices `a`, `b`, and `e` remain on
4. Ensure devices `x` and `y` are off (if present)
5. Call `ready()` when all required devices are on and others are off

## Cautions
- Single-episode evidence may not confirm universal rules
- Device `d` status requires verification as it's not explicitly mentioned in all rules
- Always validate final configuration against the policy before calling ready()

Current observations and environment feedback always override this skill.