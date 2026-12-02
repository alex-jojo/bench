# Room Setup for No Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room when all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false, ensuring only devices explicitly required by the policy are on.

## Possible Strategies
1. Verify that all booking attributes are false.
2. Identify devices that are always on (e.g., device b) based on policy rules.
3. Turn off all devices in the current on-list except those explicitly required by the policy.
4. Confirm the room is ready via `ready()`.

## Retrieved Lessons
- **room-setup-policy-booking-attributes**: Devices are on if required by at most two attributes. When all attributes are false, no devices should be on unless explicitly required.
- **multi-select-mr02-r09**: Device `b` is always on regardless of attributes.
- **room-configuration-policy-attribute-combinations**: Policy overrides initial states if they conflict with attribute requirements.

## Execution Checklist
- **Check current on-list**: `a`, `b`, `d`, `e`.
- **Turn off devices not required by policy**: `a`, `d`, `e`.
- **Leave device `b` on** (always required).
- **Call `ready()`** once all required devices are on and others are off.

## Cautions
- Device `b` is always on, regardless of attributes. Do not attempt to turn it off.
- If attributes change later, re-evaluate device requirements.
- The policy assumes no attributes are true; if attributes become true, the policy must be re-applied.
- The initial on-list may include devices not required by the policy, so they must be explicitly turned off.