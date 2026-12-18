# Setup Meeting Room for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required devices for a meeting room setup with remote attendees, based on the venue's fixed setup policy and attribute-based device selection.

## Possible Strategies
1. **Identify Required Devices**: 
   - **Video Conferencing Terminal (d)** is required when `remote_attendees` is true (confirmed by historical trajectories).
   - **Main Lighting (a)** is always required for visibility, even if `large_meeting` is false (supported by multiple trajectories).
   - **Door Occupancy Sign (b)** is optional but may be included if the venue policy requires it for remote sessions, though this is untested.
   - **Projector (c)**, **Lectern Amplification (e)**, **Shared Whiteboard Link (f)**, **Background Music (x)**, and **Decorative Lights (y)** are excluded as they depend on attributes not met (`presentation`, `training`, `breakout_groups`, etc.).

2. **Enable Devices Sequentially**: 
   - Use `enable_device(device)` for each required device (e.g., `a`, `d`).
   - Confirm room readiness with `ready()` after enabling all required devices.

## Retrieved Lessons
- **Video Conferencing Terminal (d)** is critical for remote attendees (confirmed by reward in trajectories R01, R05, R08).
- **Main Lighting (a)** is always required for visibility, even in small meetings (supported by R01, R05, R08).
- **Door Occupancy Sign (b)** is untested but included in some setups for remote sessions; avoid assuming necessity unless explicitly required.
- **Projector (c)**, **Lectern Amplification (e)**, **Shared Whiteboard Link (f)**, **Background Music (x)**, and **Decorative Lights (y)** are excluded as they depend on attributes not met (`presentation`, `training`, `breakout_groups`).

## Execution Checklist
- **Step 1**: Enable `a` (Main lighting) to ensure visibility for all attendees.
- **Step 2**: Enable `d` (Video conferencing terminal) to support remote participants.
- **Step 3**: Call `ready()` to confirm the room is set up correctly.

## Cautions
- **Avoid Including Unnecessary Devices**: Devices like `b`, `c`, `e`, `f`, `x`, or `y` are not required here and may cause failure if enabled.
- **Follow Fixed Setup Policy**: Do not assume device requirements based on names; rely strictly on attribute-based rules.
- **No Training or Breakout Groups**: Since `training` and `breakout_groups` are false, exclude devices tied to these attributes.

Current observations and environment feedback always override this skill.