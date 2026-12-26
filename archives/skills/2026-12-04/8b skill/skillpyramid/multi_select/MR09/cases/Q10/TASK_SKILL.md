# Room Setup for Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on breakout groups, presentation, and remote attendees attributes while respecting initial device states.

## Possible Strategies
1. **Breakout Groups Handling**: Ensure device x is off using the `device-x-off-breakout-groups` policy.
2. **Presentation Requirements**: Activate device a when `presentation` is true.
3. **Remote Attendees Setup**: Ensure devices d and f are on for remote participation.
4. **Device State Validation**: Turn off device c when `breakout_groups` is true.
5. **Final Verification**: Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **Breakout Groups**: Device x must be off when `breakout_groups` is true (from `device-x-off-breakout-groups`).
- **Presentation**: Device a is required when `presentation` is true (from `multi-select-mr09-r20`).
- **Remote Attendees**: Devices d and f must be on for remote participation (from `multi-select-mr09-r05`).
- **Device C Adjustment**: Device c must be off when `breakout_groups` is true (from `multi-select-mr09-r05`).

## Execution Checklist
- **Check Device States**:
  - Confirm `breakout_groups` is true → ensure device x is off.
  - Confirm `presentation` is true → ensure device a is on.
  - Confirm `remote_attendees` is true → ensure devices d and f are on.
  - Confirm `breakout_groups` is true → ensure device c is off.
- **Action Steps**:
  - If device c is on, call `set_device("c", false)`.
  - If device x is on, call `set_device("x", false)`.
  - Ensure devices a, d, and f are on.
- **Final Verification**:
  - Call `ready()` only when all required devices are on and others are off.

## Cautions
- **Initial State Conflicts**: The initial observation shows device c as on, which must be turned off despite its presence in the on-list.
- **Device Dependencies**: Avoid assuming device states not explicitly tied to attributes (e.g., device f may remain on for remote attendees).
- **Policy Precedence**: Prioritize explicit policy rules over historical patterns (e.g., device f’s state depends on breakout_groups and remote_attendees, not training).

Current observations and environment feedback always override this skill.