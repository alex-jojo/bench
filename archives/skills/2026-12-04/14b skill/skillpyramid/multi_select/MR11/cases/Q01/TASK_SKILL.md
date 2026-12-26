# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room-configuration for meetings with no active flags (all booking attributes false), ensuring compliance with fixed setup policy.

## Possible Strategies
Evaluate each device against the fixed setup policy, which requires devices to be on or off based on up to two booking attributes. When no attributes are active, assume all devices should be off unless explicitly required by default.

## Retrieved Lessons
- breakout-group-device-configuration (device state logic for specific conditions)
- multi-select-mr11-r19 (device state verification for consistency)
- multi-select-mr11-r07 (conditional device toggling based on attributes)

## Execution Checklist
1. Verify current device states from the on-list: a, b, d, e are on.
2. Apply fixed setup policy: No booking attributes are active (presentation, remote_attendees, training, large_meeting, breakout_groups all false).
3. Determine target states:
   - No attributes are active, so no devices are required to be on.
   - All devices should be off by default.
4. Turn off devices a, b, d, e if they are currently on.
5. Confirm all devices are off and call ready().

## Cautions
- Requires explicit device policy rules not provided in context; assumes default state when no attributes are active.
- Depends on accurate device catalog mapping to ensure correct device IDs are targeted.
- If historical records indicate that certain devices (e.g., a, b) are typically on for regular meetings, this may need adjustment. However, with no active flags, the policy defaults to all off.

Current observations and environment feedback always override this skill.