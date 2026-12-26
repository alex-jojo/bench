# Meeting Room Conditional Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes (breakout_groups, training, remote_attendees, large_meeting, presentation) using conditional device control rules.

## Possible Strategies
1. Parse current booking attributes
2. Apply policy rules to determine target device states:
   - Devices a, b, d, e, f must be on when breakout_groups and training are true
   - Device y must be off when training and breakout_groups are true
   - Device x must be off when remote_attendees and training are true
   - Device f is managed via breakout-groups-device-f-on rule
3. Adjust devices to target states incrementally
4. Confirm readiness with ready() call

## Retrieved Lessons
- When breakout_groups and training are both true, devices a, b, c, d, e must be on and y must be off (multi-select-mr08-r13)
- When remote_attendees and training are true, device x must be off (multi-select-mr08-r10)
- Device f must be on when breakout_groups is true (breakout-groups-device-f-on)
- Devices a, b, d must be on when presentation, remote_attendees, and large_meeting are true (multi-select-mr08-r17)

## Execution Checklist
1. Confirm current booking attributes: breakout_groups=true, training=true, remote_attendees=true, large_meeting=true, presentation=true
2. Check device states:
   - If device x is on, turn it off (required by remote_attendees and training)
   - If device y is on, turn it off (required by training and breakout_groups)
   - Ensure devices a, b, d, e are on (required by multiple attributes)
   - Ensure device f is on (via breakout-groups-device-f-on rule)
3. Verify final on-list includes: a, b, d, e, f
4. Verify final on-list excludes: x, y
5. Call ready() when all targets are met

## Cautions
- Requires explicit policy rules for each device; may need additional context for device-specific rules not covered in retrieved skills
- Device x and y must be explicitly turned off even if not mentioned in some rules
- Breakout-groups-device-f-on rule must be applied separately when breakout_groups is true
- Always verify final on-list matches target states before calling ready()

Current observations and environment feedback always override this skill.