# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with remote attendees by applying a fixed setup policy based on booking attributes, ensuring all required devices are on and others are off.

## Possible Strategies
1. **Determine Required Devices**: Based on `remote_attendees = true`, ensure devices `f` and `y` are on (per device-configuration-policy). 
2. **Adjust Initial State**: Turn off devices not required by attributes (e.g., `a`, `x` if not explicitly needed). 
3. **Verify Final State**: Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **device-configuration-policy**: 
  - `remote_attendees = true` → `f` and `y` must be **on**.
  - Non-required devices (e.g., `a`, `x`) should be **off** unless explicitly required by another attribute.
- **multi-select-mr02-r20**: 
  - `remote_attendees = true` may require `x` to be **off** (contrary to initial state).
- **multi-select-mr02-r06**: 
  - `remote_attendees = true` with `training = false` and `large_meeting = false` implies no explicit requirement for `a` or `x`.

## Execution Checklist
1. **Check Initial State**: 
   - Current devices on: `a`, `x` (from initial observation).
   - Determine if these devices are required by attributes (e.g., `a` is not required here).
2. **Adjust Devices**: 
   - Turn **off** `a` and `x` (non-required for this configuration).
   - Turn **on** `f` and `y` (required for `remote_attendees = true`).
3. **Final Verification**: 
   - Ensure no other devices are on (e.g., `b`, `c`, `d`, `e` should be off).
   - Call `ready()` only when all required devices are on and others are off.

## Cautions
- **Ambiguity in Device Roles**: Without explicit device catalog mappings, assumptions about device functions (e.g., `x` as a video conferencing tool) may affect decisions.
- **Overlapping Rules**: If multiple attributes apply (e.g., `training = true`), prioritize explicit rules over defaults.
- **Initial State Overrides**: If the initial state already matches the target configuration, call `ready()` immediately.

Current observations and environment feedback always override this skill.