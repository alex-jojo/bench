# Breakout Room Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for breakout groups with remote attendees by ensuring required devices are on and non-required devices are off, following historical setup patterns and policy.

## Possible Strategies
1. Activate devices **a** and **b** for breakout groups using the `breakout-groups-activate-a-b` skill.
2. Deactivate device **x** if it is not required for the current booking attributes.
3. Verify final state matches policy requirements before confirming readiness.

## Retrieved Lessons
- **breakout-groups-activate-a-b**: Ensures devices **a** and **b** are on when `breakout_groups` is true.
- **multi-select-mr10-r02**: Indicates device **x** may need deactivation in breakout scenarios, though specific conditions apply to training/presentation contexts.

## Execution Checklist
1. Confirm `breakout_groups` is true and `remote_attendees` is true via booking observation.
2. Execute `breakout-groups-activate-a-b` to ensure devices **a** and **b** are on.
   - If device **b** is not already on, turn it on using `set_device("b", true)`.
3. Check if device **x** is on in the current `on-list`.
   - If **x** is on, turn it off using `set_device("x", false)` (as it is not required for breakout groups with remote attendees).
4. After all adjustments, call `ready()` to confirm the room is configured correctly.

## Cautions
- Device **b** may not be present in the initial observation; ensure it is explicitly turned on if missing.
- Remote attendees may require additional devices not specified in retrieved skills; verify all requirements are met.
- Device **x** deactivation is context-dependent; only turn it off if it is not required for the current booking attributes.

Current observations and environment feedback always override this skill.