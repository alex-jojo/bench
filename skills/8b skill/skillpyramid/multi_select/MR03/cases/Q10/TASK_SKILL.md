# Meeting Room Setup Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room devices based on attributes: breakout groups, large meeting, remote attendees, and training.

## Possible Strategies
1. **Identify Required Devices**: 
   - **Video conferencing terminal (d)**: Mandatory for training sessions, regardless of remote attendance.
   - **Shared whiteboard link (f)**: Required for breakout groups to enable collaboration.
   - **Main lighting (a)**: Necessary for large meetings to ensure visibility.
   - **Door occupancy sign (b)**: Required for large meetings to indicate room status.
2. **Enable Devices Sequentially**: Use `enable_device` for each required device once.
3. **Confirm Readiness**: Call `ready()` after enabling all required devices.

## Retrieved Lessons
- **Training Sessions**: Always enable `d` (Video conferencing terminal) as confirmed by historical trajectories (R04, R02, R19).
- **Breakout Groups**: Enable `f` (Shared whiteboard link) for collaborative work.
- **Large Meetings**: Enable `a` (Main lighting) and `b` (Door occupancy sign) to support visibility and room status.
- **Remote Attendees**: `d` ensures connectivity for remote participants.

## Execution Checklist
- **Check Attributes**: Confirm `training = true`, `large_meeting = true`, `remote_attendees = true`, `breakout_groups = true`.
- **Enable Devices**:
  - `d` (Video conferencing terminal) for training and remote attendance.
  - `f` (Shared whiteboard link) for breakout groups.
  - `a` (Main lighting) for large meetings.
  - `b` (Door occupancy sign) for large meetings.
- **Call `ready()`**: After enabling all required devices to confirm room readiness.

## Cautions
- **Avoid Assumptions**: Do not enable devices based on their names; follow the fixed setup policy strictly.
- **No Extra Devices**: Ensure only required devices (`a`, `b`, `d`, `f`) are enabled to prevent failure.
- **Policy Compliance**: Adhere to the fixed setup policy for large meetings and training sessions.

Current observations and environment feedback always override this skill.