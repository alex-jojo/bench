# Meeting Room Configuration Policy for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for large meetings by applying attribute-driven device state rules, ensuring required devices are on and non-required devices are off.

## Possible Strategies
1. Evaluate booking attributes to identify active conditions (large_meeting: true, others false)
2. Apply device configuration rules derived from localized skills (e.g., device c must be on for large_meeting)
3. Turn off any devices not explicitly required by the setup policy
4. Confirm readiness by calling `ready()` when all devices match the target state

## Retrieved Lessons
- From **room-configuration-policy**: Device states are determined by evaluating booking attributes and applying attribute-specific rules.
- From **multi-select-mr05-r09**: Device `c` should be on when `large_meeting` is true. Devices `d` and `x` should be off when `remote_attendees` and `breakout_groups` are false.
- From **multi-select-mr05-r08**: Device `f` should be off when `remote_attendees` is true, but this does not apply here as `remote_attendees` is false.

## Execution Checklist
1. Confirm current booking attributes: large_meeting is true, others are false
2. Verify device `c` is on (already on in initial observation)
3. Turn off devices not required for large meetings:
   - Device `e` (no rule indicates it should be on for large meetings)
   - Device `f` (no rule indicates it should be on for large meetings)
   - Device `y` (no rule indicates it should be on for large meetings)
4. Ensure all other devices (not mentioned in rules) are off
5. Call `ready()` when all required devices are on and others are off

## Cautions
- This skill assumes device `c` is the only required device for large meetings based on available evidence. Additional testing may reveal other required devices.
- If devices `e`, `f`, or `y` are required for large meetings under different attribute combinations, this skill may need refinement.
- Always validate against the current observation and environment feedback to ensure accuracy.

Current observations and environment feedback always override this skill.