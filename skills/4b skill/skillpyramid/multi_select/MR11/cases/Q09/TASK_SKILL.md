# Training with Large Meeting Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a reusable setup for training sessions with large meetings, ensuring essential devices are always enabled when breakout groups are not required.

## Possible Strategies
Use the fixed setup policy and attribute-based requirements to identify necessary devices. Enable devices based on training, large meeting, and breakout group status.

## Retrieved Lessons
- **training-large-meeting-fixed-devices**: Enables main lighting (a), door occupancy sign (b), projector (c), and lectern amplification (e) for training sessions with large meetings and no breakout groups.
- **multi-select-mr11-r07**: Confirms main lighting (a), door occupancy sign (b), and shared whiteboard link (f) are enabled for training with large meetings, though breakout groups are false here.

## Execution Checklist
1. **Check attributes**: Training is true, large_meeting is true, breakout_groups is false.
2. **Enable devices**:
   - Call `enable_device("a")` (Main lighting) for visibility in large in-person events.
   - Call `enable_device("b")` (Door occupancy sign) as part of fixed setup policy.
   - Call `enable_device("c")` (Projector) for training sessions with large groups.
   - Call `enable_device("e")` (Lectern amplification) for amplifying speech in large spaces.
3. **Confirm readiness**: Call `ready()` after all required devices are enabled.

## Cautions
- Ensure no unnecessary devices (e.g., shared whiteboard link f, video conferencing terminal d) are enabled.
- Verify attribute values before enabling devices.
- If breakout groups were true, shared whiteboard link (f) would be required, but it is not in this scenario.
- Always confirm the on-list contains exactly the required devices before calling `ready()`.