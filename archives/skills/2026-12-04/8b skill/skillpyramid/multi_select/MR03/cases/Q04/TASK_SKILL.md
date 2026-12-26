# Room Setup by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes like presentation, remote attendees, and breakout groups, ensuring all required devices are on and others are off.

## Possible Strategies
1. **Identify required devices** using the booking attributes (presentation, remote_attendees, breakout_groups, etc.).
2. **Check current device states** against the target configuration.
3. **Adjust switches one at a time** using `set_device` for any discrepancies.
4. **Confirm readiness** with `ready()` once all required devices are on and others are off.

## Retrieved Lessons
- **Device 'a'**: Always on for large meetings and presentations. Already on.
- **Device 'b'**: Always on for training, breakout groups, and large meetings. Already on.
- **Device 'c'**: On if `presentation` is true. Turn on since presentation is true.
- **Device 'd'**: On if `breakout_groups` is true and `large_meeting` is false. Already on.
- **Device 'e'**: On if `breakout_groups` or `large_meeting` is true. Already on.
- **Device 'f'**: On if `breakout_groups` is true. Turn on since breakout groups are true.
- **Device 'x'**: Off if `remote_attendees` or `large_meeting` is true. Already off.
- **Device 'y'**: Off if `remote_attendees` or `large_meeting` is true. Already off.

## Execution Checklist
- **Check device 'c'**: If off, call `set_device('c', true)`.
- **Check device 'f'**: If off, call `set_device('f', true)`.
- **Verify all required devices** (a, b, c, d, e, f) are on.
- **Ensure non-required devices** (x, y) are off.
- **Call `ready()`** once all adjustments are complete.

## Cautions
- **Prioritize `large_meeting`** over `breakout_groups` for conflicting rules (e.g., device 'd' and 'y').
- **Do not modify always-on devices** (a, b) unless explicitly required by attributes.
- **Reserve one call** for `ready()` to confirm the final state.
Current observations and environment feedback always override this skill.