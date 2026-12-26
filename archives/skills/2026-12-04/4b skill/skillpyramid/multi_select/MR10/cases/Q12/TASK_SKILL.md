# Setup Room for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices required for remote_attendees based on the policy and historical patterns.
2. Adjust devices to match the target states derived from the booking attributes.
3. Confirm readiness by calling `ready()` once all requirements are met.

## Retrieved Lessons
- **multi-select-mr10-r20**: When `remote_attendees` is true, devices `a`, `b`, `d`, and `f` should be on.
- **multi-select-mr10-r05**: When `remote_attendees` is true and `breakout_groups` is false, devices `d` and `f` are on, while `c` is off.

## Execution Checklist
- **Check current on-list**: Devices `a`, `b`, `d` are already on.
- **Identify missing devices**: Device `f` is off and needs to be turned on.
- **Set device `f` to on**: Use `set_device("f", true)`.
- **Confirm readiness**: Call `ready()` once all required devices are on and others are off.

## Cautions
- Assumes device catalog mappings align with historical patterns. Adjust if initial states differ from policy.
- Ensure no other devices (e.g., `c`, `e`, `x`, `y`) are unnecessarily on.
- Verify that turning on `f` does not conflict with other attributes (e.g., `training`, `presentation`).

Current observations and environment feedback always override this skill.