# Breakout Groups and Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration for bookings with breakout groups and presentations, ensuring device f is activated for breakout groups and presentation requirements are met.

## Possible Strategies
1. Verify breakout_groups and presentation attributes are true
2. Activate device f using breakout group handling logic
3. Power off non-required devices (e.g., e)
4. Confirm all required devices are on and non-required devices are off
5. Execute ready() when configuration is complete

## Retrieved Lessons
- breakout-groups-enable-f: Ensures device f is on when breakout_groups is true
- multi-select-mr04-r07: Shows training with breakout groups requires a, b, d on and e off
- multi-select-mr04-r10: Indicates presentation with breakout groups may require a, b, d, f on

## Execution Checklist
1. Check if breakout_groups and presentation attributes are true in booking
2. If device e is on, turn it off using set_device("e", false)
3. If device f is off, turn it on using set_device("f", true)
4. Confirm final on-list contains a, b, d, f and excludes e
5. Call ready() when all required devices are on and others are off

## Cautions
- Device f must be explicitly activated for breakout groups even if not mentioned in other rules
- Device e should be powered off for presentation scenarios with breakout groups
- Only apply to bookings with breakout_groups and presentation attributes true
- Verify device states incrementally, one switch at a time

Current observations and environment feedback always override this skill.