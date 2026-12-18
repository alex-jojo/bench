# Device Enablement for Meeting Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required devices based on meeting attributes (presentation, remote attendees, breakout groups) and enable them systematically to prepare the room.

## Possible Strategies
1. **Identify Required Devices**: 
   - **Video conferencing terminal (d)** for remote attendees.
   - **Projector (c)** for presentation.
   - **Lectern amplification (e)** for presentation.
   - **Shared whiteboard link (f)** for breakout groups.
   - **Main lighting (a)** for visibility during breakout sessions.
2. **Enable Devices Sequentially**: 
   - Activate each device one at a time using `enable_device(device)`.
3. **Confirm Room Readiness**: 
   - Call `ready()` to confirm the room is configured correctly.

## Retrieved Lessons
- **multi-select-mr11-r06**: Enabled `d`, `b`, `a`, `f` for large meetings with remote attendees and breakout groups. 
- **multi-select-mr11-r16**: Highlighted the necessity of `e` (lectern amplification) for presentations.
- **multi-select-mr11-r05**: Used `d`, `a`, `b`, `f` for training with remote attendees and breakout groups, excluding `c` (no presentation).

## Execution Checklist
- **Check Attributes**: 
  - `presentation = true` → Enable `c` (projector) and `e` (lectern amplification).
  - `remote_attendees = true` → Enable `d` (video conferencing terminal).
  - `breakout_groups = true` → Enable `f` (shared whiteboard link).
  - `large_meeting = false` → Skip `b` (door occupancy sign).
- **Enable Devices**: 
  - Call `enable_device("a")` for main lighting.
  - Call `enable_device("c")` for projector.
  - Call `enable_device("d")` for video conferencing terminal.
  - Call `enable_device("e")` for lectern amplification.
  - Call `enable_device("f")` for shared whiteboard link.
- **Confirm Readiness**: 
  - Call `ready()` to finalize the setup.

## Cautions
- **Avoid Assumptions**: Do not enable devices based solely on attribute names; verify necessity against the fixed setup policy.
- **Exclude Unnecessary Devices**: Ensure `b` (door occupancy sign) is not enabled since `large_meeting = false`.
- **Verify Presentation Requirements**: Enable `c` (projector) and `e` (lectern amplification) explicitly for `presentation = true`.

Current observations and environment feedback always override this skill.