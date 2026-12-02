# Room Setup Configuration Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room according to the booking attributes (large_meeting: true, training: true) to ensure required devices are on and others are off.

## Possible Strategies
1. Map booking attributes to device requirements using the policy rules.
2. Adjust device states to match the target configuration.
3. Confirm readiness by ensuring all required devices are on and others are off.

## Retrieved Lessons
- **Training (true)** requires devices `b` and `c` to be on (from multi-select-mr06-r13).
- **Large_meeting (true)** requires devices `d`, `e`, and `f` to be on (from multi-select-mr06-r07).
- **Breakout_groups (false)** does not require additional devices.
- **Presentation (false)** and **remote_attendees (false)** do not trigger device requirements.

## Execution Checklist
1. **Check current device states**: Devices `c`, `e`, `f`, `y` are on (from initial observation).
2. **Determine required devices**:
   - **Training**: `b`, `c` must be on.
   - **Large_meeting**: `d`, `e`, `f` must be on.
   - **Presentation**: false, so no requirement for `a` or `y`.
3. **Adjust device states**:
   - Turn on `a` (required by training).
   - Turn on `b` (required by training).
   - Turn on `d` (required by large_meeting).
   - Turn off `y` (not required by any attributes).
4. **Confirm readiness**:
   - All required devices (`a`, `b`, `c`, `d`, `e`, `f`) are on.
   - All non-required devices (`y`) are off.
   - Call `ready()` when complete.

## Cautions
- Initial device states may already match the target configuration.
- Only devices listed in the on-list should be adjusted.
- Avoid redundant calls to `set_device` for devices already in the correct state.
- If any device is incorrectly turned off, it may violate the policy and lead to task failure.

Current observations and environment feedback always override this skill.