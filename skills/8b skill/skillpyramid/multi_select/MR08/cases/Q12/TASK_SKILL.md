# Device Configuration for Remote Meeting Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting rooms with remote attendees by applying attribute-driven device policies to ensure all required devices are on and others are off.

## Possible Strategies
1. **Identify Required Devices**: Based on `remote_attendees: true`, apply rules from retrieved skills to determine device states.
2. **Verify Initial State**: Check current device states against target states derived from booking attributes.
3. **Adjust Devices**: Use `set_device` to toggle switches one at a time, ensuring compliance with the fixed setup policy.
4. **Confirm Configuration**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Remote Attendees Rule**: When `remote_attendees` is true, devices `x` and `y` must be off (from `multi-select-mr08-r20` and `device-configuration-attribute-combination`).
- **Fixed Policy Enforcement**: Ensure all devices align with the venue’s policy, prioritizing `remote_attendees` requirements over other attributes.
- **State Verification**: Confirm device states match the target configuration derived from attribute combinations (from `device-configuration-attribute-combination`).

## Execution Checklist
- **Check `remote_attendees`**: Confirm `remote_attendees` is true (current booking attribute).
- **Turn Off `x` and `y`**: Use `set_device("x", false)` and `set_device("y", false)` to comply with remote attendee requirements.
- **Verify Other Devices**: Ensure devices `a`, `b`, and `d` remain on if required by policy (no explicit rules apply here, so leave as initial state).
- **Call `ready()`**: Finalize configuration once all adjustments are complete.

## Cautions
- **Ambiguity in Device Requirements**: Some devices (e.g., `a`, `b`, `d`) may have untested requirements. If their states conflict with policy, re-evaluate based on attribute interactions.
- **No Overriding Rules**: Avoid applying rules from other attributes (e.g., `training`, `presentation`) unless explicitly confirmed by the policy.
- **Final Verification**: Always call `ready()` to confirm the room is configured correctly, even if no changes were needed.

Current observations and environment feedback always override this skill.