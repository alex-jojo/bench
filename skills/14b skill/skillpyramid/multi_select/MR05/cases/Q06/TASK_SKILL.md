# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply attribute-driven device configuration rules for room setup based on booking attributes (breakout_groups, remote_attendees, etc.)

## Possible Strategies
1. Evaluate current booking attributes (breakout_groups=true, remote_attendees=true)
2. Apply rules from retrieved skills for breakout_groups (turn on devices a and b)
3. Verify initial state (a and x are on)
4. Adjust devices to match policy (turn on b if needed, turn off x if required)
5. Confirm setup with ready()

## Retrieved Lessons
- From **room-configuration-policy**: Use attribute-driven rules to determine device states
- From **multi-select-mr05-r01**: Breakout groups require devices a and b to be on
- From **multi-select-mr05-r09**: When remote_attendees is false, devices d and x should be off (though this may not apply directly here)

## Execution Checklist
1. Verify current booking attributes: breakout_groups=true, remote_attendees=true
2. Check device states:
   - Device a: Already on (per initial observation)
   - Device b: Check current state (unknown from observation, must be verified)
   - Device x: On (per initial observation), but may need to be turned off based on breakout_groups rules
3. Apply configuration:
   - Ensure device b is on (if off, use set_device)
   - Ensure device x is off (if on, use set_device)
4. Confirm all other devices are off (no explicit rules for other devices, but follow policy to turn off non-required devices)
5. Call ready() when all required devices are on and others are off

## Cautions
- Rules are provisional and may require refinement based on additional data
- Conflicting attribute combinations may require prioritization
- A single episode cannot confirm universal rules; policies must be validated across multiple bookings
- Must follow one-switch-at-a-time constraint
- Avoid assuming device functions not explicitly described in retrieved skills

Current observations and environment feedback always override this skill.