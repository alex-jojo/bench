# Large Meeting Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply room setup policy for large meetings, ensuring required devices are on and others off based on booking attributes.

## Possible Strategies
1. Identify required devices for large_meeting attribute (a, b, c, e on; f, y off)
2. Adjust devices incrementally to match target state
3. Confirm readiness with `ready()` call when all devices match policy

## Retrieved Lessons
- From multi-select-mr02-r10: Large meetings may require specific device combinations, especially when combined with breakout groups
- From multi-select-mr02-r12: When breakout_groups is false, devices f and y should be off
- From multi-select-mr02-r09: For large_meeting without breakout groups, devices a, b, c, e should be on

## Execution Checklist
1. Verify current device states from initial observation
2. If device a is off, set it to on
3. If device b is off, set it to on
4. If device f is on, set it to off
5. If device y is on, set it to off
6. Confirm all required devices (a, b, c, e) are on and others (f, y) are off
7. Call `ready()` to finalize setup

## Cautions
- Assumes fixed policy rules for large_meeting attribute not explicitly documented
- Requires explicit device-policy mappings not directly provided
- May need to infer device roles from initial observation
- Only applies when large_meeting is true and breakout_groups is false

Current observations and environment feedback always override this skill.