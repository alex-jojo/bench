# Meeting Room Setup for Breakout, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for breakout groups, presentation, and remote attendees by ensuring devices 'a', 'b', 'c', and 'd' are on, while turning off devices 'e', 'f', and 'x'.

## Possible Strategies
1. Turn on devices **a**, **b**, and **c** if they are off.
2. Turn off devices **e**, **f**, and **x** if they are on.
3. Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **multi-select-mr10-r16** ensures devices 'a', 'b', 'c', and 'd' are on for presentation and remote attendees.
- **activate-a-b-deactivate-y** handles core activation logic for breakout groups, but is not required here since training is false.
- **configure-training-breakout-groups** is irrelevant as training is false.

## Execution Checklist
- **Check device 'a'**: Ensure it is on (already on in initial state).
- **Check device 'b'**: Ensure it is on (already on in initial state).
- **Check device 'c'**: Turn on if off.
- **Check device 'd'**: Ensure it is on (already on in initial state).
- **Check device 'e'**: Turn off if on (initially on, must be turned off).
- **Check device 'f'**: Turn off if on (initially off, no action needed).
- **Check device 'x'**: Turn off if on (initially off, no action needed).
- **Call `ready()`**: Confirm all required devices are on and others are off.

## Cautions
- The initial state may already satisfy some requirements (e.g., 'a', 'b', 'd' are on).
- Device 'e' must be explicitly turned off as it is not part of the required on-list.
- Attribute interactions (e.g., breakout_groups) may affect device states beyond the listed devices.
- Reserve one call to finalize with `ready()`.

Current observations and environment feedback always override this skill.