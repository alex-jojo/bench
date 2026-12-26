# Meeting Room Breakout Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings with breakout groups, presentations, and remote attendees based on room setup policies and retrieved skill patterns.

## Possible Strategies
1. Identify devices required by breakout_groups attribute using breakout-groups-enable-f
2. Confirm presentation-related devices are appropriately configured
3. Ensure remote_attendees infrastructure is active
4. Disable non-essential devices based on attribute combinations

## Retrieved Lessons
- **breakout-groups-enable-f**: Device f should be on when breakout_groups is true
- **multi-select-mr04-r05**: When breakout_groups and remote_attendees are true, devices d, e, f must be on and c must be off
- **multi-select-mr04-r16**: When presentation and remote_attendees are true, devices a, b, c, d must be on

## Execution Checklist
1. Verify breakout_groups is true in booking attributes
2. [reuse skill: breakout-groups-enable-f | when: breakout_groups=true | provides: device f must be on]
3. Check if remote_attendees is true
4. If remote_attendees is true, ensure:
   - Device e is on (if not already on)
   - Device c is off (if not already off)
5. Check if presentation is true
6. If presentation is true, ensure:
   - Devices a, b, c, d are on (if not already on)
7. Confirm final on-list matches required devices:
   - a, b, d must be on
   - c must be off
   - e must be on
   - f must be on
8. Call ready() when all required devices are on and non-required devices are off

## Cautions
- Device rules may vary by room; must verify current observation against policy
- Avoid over-configuring when attributes are false
- Be cautious with device f when breakout_groups is true
- Conflicting rules between retrieved skills may require prioritization based on attribute combinations

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: breakout-groups-enable-f | when: the workflow needs breakout-groups-enable-f | provides: Enable device f when breakout_groups is true]