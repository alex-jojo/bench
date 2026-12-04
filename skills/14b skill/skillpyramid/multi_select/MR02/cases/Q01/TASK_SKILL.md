# Room Setup for Default State (No Active Flags)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to the setup policy when no booking attributes are active (all flags false).

## Possible Strategies
Determine required device states based on inactive booking flags and apply default policy. Since no attributes are active, assume minimal device activation unless explicitly required by the setup policy.

## Retrieved Lessons
- breakout-group-device-control: Establishes device state patterns for breakout groups (devices a and b on, others off when breakout_groups is true)
- multi-select-mr02-r10: Provides context for device configuration with meeting room parameters

## Execution Checklist
1. Verify that all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false
2. Apply default policy: When no attributes are active, assume only essential devices should be on (typically none unless specified)
3. Compare current device states with target states:
   - Devices a, b, d, e are currently on (from initial observation)
   - Target state for inactive attributes is likely all devices off
4. Adjust devices to match policy requirements:
   - Turn off devices a, b, d, e if they are on
5. Confirm room readiness with ready() call

## Cautions
- The setup policy for inactive attributes may not be fully documented in retrieved skills
- If all switches start correct, the room can succeed with zero process points
- Always verify that the final on-list matches the expected target state for inactive attributes

Current observations and environment feedback always override this skill.