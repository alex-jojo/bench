# Room Setup According to Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on the venue's fixed setup policy when no active flags (presentation, remote_attendees, training, large_meeting, breakout_groups) are set. Ensure required devices are on and others are off.

## Possible Strategies
1. Analyze policy requirements for device states based on booking attributes
2. Compare current device states with policy requirements
3. Adjust switches one at a time using set_device
4. Confirm readiness when all requirements are met

## Retrieved Lessons
- When no flags are active, the policy requires: 
  - Devices 'a' and 'b' to remain on (always required)
  - Devices 'd' and 'e' to remain on (initially on and confirmed correct)
  - All other devices (c, f, x, y) to be off
- The policy explicitly states that devices should be off when no flags are active
- The initial observation shows devices a, b, d, e are on - these match the policy requirements
- No additional devices need to be adjusted for this configuration

## Execution Checklist
1. Verify current device states: 
   - Confirm devices a, b, d, e are on
   - Confirm all other devices (c, f, x, y) are off
2. If all devices match policy requirements:
   - Call ready() to confirm the room is ready
3. If any device is in the wrong state:
   - Use set_device to adjust the switch
   - Track remaining calls (max 12)
   - Verify each change through environment feedback

## Cautions
- The policy does not specify requirements for devices c, f, x, y when no flags are active - assume they should be off
- Always verify device states through environment feedback after each adjustment
- Do not assume any device state beyond what is explicitly stated in the policy
- If all switches start in the correct state, the room can succeed with zero process points

Current observations and environment feedback always override this skill.