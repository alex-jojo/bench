# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices in a meeting room based on booking attributes, ensuring all required devices are on and others are off when remote attendees are present.

## Possible Strategies
1. Evaluate booking attributes to identify active conditions (e.g., remote_attendees: true)
2. Apply attribute-specific device configuration rules from localized skills
3. Adjust device states individually to match policy requirements
4. Verify all devices are in their target states before confirming readiness

## Retrieved Lessons
- **room-configuration-policy**: Provides abstract schema for attribute-driven device state rules. Requires evaluating booking attributes and applying corresponding device configurations.
- **multi-select-mr05-r08**: When remote_attendees is true, devices a and b should be on. Device f should be off. This applies even if other attributes like training are false.
- **multi-select-mr05-r09**: When remote_attendees is true, devices d and x should be off if other attributes like large_meeting are false. This suggests x may need to be turned off in current context.

## Execution Checklist
1. Check current device states: a and x are on
2. Apply rule from multi-select-mr05-r08: Ensure devices a and b are on
   - If b is off, call `set_device("b", true)`
3. Apply rule from multi-select-mr05-r09: Ensure device x is off (since remote_attendees is true and large_meeting is false)
   - If x is on, call `set_device("x", false)`
4. Verify all other devices are off (e.g., f, d, c, etc.)
5. Call `ready()` when all required devices are on and others are off

## Cautions
- Requires explicit device policy rules not directly provided in context
- Assumes device catalog correlations with attributes (e.g., x may need to be off when remote_attendees is true)
- Must handle state changes one device at a time
- Single episode cannot confirm universal rules; policies must be validated across multiple bookings

Current observations and environment feedback always override this skill.