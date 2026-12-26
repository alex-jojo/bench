# Room Configuration Policy Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation) to meet the venue's fixed setup policy.

## Possible Strategies
1. Identify devices required by attribute combinations (e.g., training + remote_attendees, large_meeting + breakout_groups).
2. Apply the policy: devices are on if required by at most two attributes, off otherwise.
3. Adjust devices one at a time to achieve the desired configuration.
4. Confirm readiness by calling the ready() function.

## Retrieved Lessons
- **Training + remote_attendees + breakout_groups**: Devices `a`, `b`, `d` must be on; `e`, `f` must be off.
- **Training + remote_attendees + large_meeting**: Devices `a`, `b`, `d`, `e` must be on.
- **Presentation + large_meeting**: Devices `a`, `c`, `e` must be on.
- **Breakout_groups**: Devices `e`, `f` must be off.
- **Large_meeting**: Devices `d`, `e` must be on.

## Execution Checklist
- **Check device states**: 
  - `x` and `y` are not required by any attributes → turn them off.
  - `a`, `b`, `c`, `d`, `e` are required by attribute combinations → turn them on.
- **Adjust devices**:
  - Turn off `x` and `y` if they are on.
  - Turn on `a`, `b`, `c`, `d`, `e` if they are off.
- **Confirm readiness**: Call `ready()` once all required devices are on and others are off.

## Cautions
- Ensure no device is toggled unnecessarily.
- Verify that each device is governed by at most two attributes.
- Avoid assuming device states if initial observations already match the target configuration.
- If a device is always on/off (e.g., `b` in some scenarios), respect the policy override.
- Use `set_device(device, on)` to adjust states one at a time.