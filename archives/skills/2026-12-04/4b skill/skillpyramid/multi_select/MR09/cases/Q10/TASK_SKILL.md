# Setup Meeting Room for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a meeting with breakout groups, presentation, and remote attendees. Ensure required devices are on, others are off, and confirm readiness.

## Possible Strategies
1. Identify devices required by breakout_groups, remote_attendees, and presentation.
2. Adjust device states using `set_device()` to match policy requirements.
3. Verify all required devices are on and non-required devices are off.
4. Call `ready()` once complete.

## Retrieved Lessons
- **Breakout Groups (true)**: Device `d` must be on (confirmed in initial state).
- **Presentation (true)**: Devices `a` and `c` must be on (confirmed in initial state).
- **Remote Attendees (true)**: Devices `f` must be on (confirmed in initial state); `x` must be off (already off).
- **Large Meeting (false)**: Devices `x` and `y` must be off (already off).

## Execution Checklist
1. **Check Device b**: Not required by any attribute (breakout_groups, presentation, remote_attendees). Turn it off.
2. **Verify Required Devices**: `a`, `c`, `d`, `f` are on (confirmed in initial state).
3. **Ensure Non-Required Devices**: `x`, `y` are off (already off).
4. **Call ready()**: All required devices are on, non-required devices are off.

## Cautions
- Policy allows devices to be on if required by up to two attributes.
- Initial device states may already match the target; verify before adjusting.
- If `ready()` is called prematurely, the task may fail. Only call it once all devices are correctly configured.