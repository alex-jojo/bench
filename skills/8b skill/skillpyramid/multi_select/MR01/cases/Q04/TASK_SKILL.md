# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the devices required for a meeting room setup based on the attributes: presentation, remote attendees, and breakout groups.

## Possible Strategies
1. **Identify Required Devices**: 
   - **Projector (c)** is required for `presentation = true`.
   - **Video Conferencing Terminal (d)** is required for `remote_attendees = true`.
   - **Shared Whiteboard Link (f)** is required for `breakout_groups = true` (as training is false).
2. **Enable Devices Sequentially**: Use `enable_device(device)` for each required device.
3. **Confirm Readiness**: Call `ready()` after enabling all required devices.

## Retrieved Lessons
- **Device c (Projector)**: Enabled for `presentation = true` (from `multi-select-mr01-r01`).
- **Device d (Video Conferencing Terminal)**: Enabled for `remote_attendees = true` (from `multi-select-mr01-r01`).
- **Device f (Shared Whiteboard Link)**: Enabled for `breakout_groups = true` (from `device-requirements-training-presentations-breakout-groups`).

## Execution Checklist
1. **Check Attributes**: 
   - `presentation = true` → Enable **c**.
   - `remote_attendees = true` → Enable **d**.
   - `breakout_groups = true` → Enable **f**.
2. **Enable Devices**:
   - Call `enable_device("c")`.
   - Call `enable_device("d")`.
   - Call `enable_device("f")`.
3. **Confirm Readiness**:
   - Call `ready()` to confirm the room is ready.

## Cautions
- **Avoid Over-Enabling**: Ensure only devices tied to the current attributes are enabled.
- **Policy Compliance**: Follow the policy that devices are evaluated based on attributes, not names.
- **No Training**: Since `training = false`, exclude devices specific to training (e.g., `b`, `e`).

Current observations and environment feedback always override this skill.