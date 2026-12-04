# Meeting Room Configuration for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based device configuration for meetings with breakout groups and remote attendees.

## Possible Strategies
Use the fixed setup policy to determine device states based on the combination of breakout_groups (true) and remote_attendees (true). Apply rules from historical episodes to set required devices on and others off.

## Retrieved Lessons
- **attribute-based-device-configuration**: Use combinations of up to two booking attributes (breakout_groups + remote_attendees) to determine device states.
- **multi-select-mr07-r05**: When breakout_groups and remote_attendees are true, devices d, e, f must be on and c must be off.
- **multi-select-mr07-r02**: When breakout_groups is true, devices e and f must be on, and devices a and x must be off.

## Execution Checklist
1. **Turn off devices a and x** (required by breakout_groups).
2. **Turn on devices d, e, and f** (required by breakout_groups + remote_attendees).
3. **Ensure device c is off** (required by breakout_groups + remote_attendees).
4. **Verify no other devices are on** (devices b, y, and others not mentioned in rules should be off).
5. **Call ready()** when all required devices are on and others are off.

## Cautions
- The setup policy may not explicitly state all device requirements; infer from attribute combinations and historical rules.
- Avoid turning on devices not specified by the rules (e.g., b, y).
- If the initial state already matches the target configuration, call ready() immediately.
- Do not make assumptions about device states beyond the provided rules.

Current observations and environment feedback always override this skill.