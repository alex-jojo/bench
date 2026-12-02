# Configure Remote Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for bookings with remote attendees using attribute-based device configuration policies to ensure all required devices are on and others are off.

## Possible Strategies
1. Evaluate booking attributes (remote_attendees: true, others: false)
2. Apply policy rules for remote_attendees: activate a, b, c; disable others
3. Adjust switches one at a time using set_device
4. Confirm final state matches target configuration via ready()

## Retrieved Lessons
- From attribute-driven-device-configuration: remote_attendees requires a, b, c to be on and all others off
- From multi-select-mr01-r16: remote_attendees configuration pattern activates a, b, c and disables others
- From multi-select-mr01-r08: training/session configuration logic confirms device states for remote attendees

## Execution Checklist
- Check current on-list: a, b, d, x, y
- Turn on device c (required for remote_attendees)
- Turn off devices d, x, y (not required for remote_attendees)
- Verify final on-list contains only a, b, c
- Call ready() when all required devices are on and others are off

## Cautions
- Policy rules may require up to two attributes per device
- Starting state may already match target configuration
- Action_space limitations require abstract operations without specific commands
- Conflicts between attributes (e.g., breakout_groups vs. training) are not handled

Current observations and environment feedback always override this skill.