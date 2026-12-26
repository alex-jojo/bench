# Configure Room for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings with breakout groups and remote attendees by enabling required terminals, whiteboards, and lighting based on policy and retrieved skills.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees using the `enable-video-conferencing-when-remote` skill.
2. Enable shared whiteboard link (f) for breakout groups based on retrieved skill guidance.
3. Enable main lighting (a) unconditionally as required in all cases per retrieved skill.
4. Confirm room readiness with `ready()` after enabling required devices.

## Retrieved Lessons
- **enable-video-conferencing-when-remote**: Enables device d when `remote_attendees` is true.
- **multi-select-mr09-r02**: Requires main lighting (a) in all cases and enables shared whiteboard link (f) for breakout groups.

## Execution Checklist
1. Check if `remote_attendees` is true (current profile: true).
   - If true, enable device d using `enable_device("d")` (reward +1).
2. Check if `breakout_groups` is true (current profile: true).
   - If true, enable device f using `enable_device("f")` (reward +1).
3. Enable device a (Main lighting) unconditionally using `enable_device("a")` (reward +1).
4. Confirm the on-list contains exactly ["a", "d", "f"].
5. Call `ready()` to finalize the configuration.

## Cautions
- Do not assume device requirements based on names alone. Verify against policy and reference material.
- Avoid enabling devices not explicitly supported by retrieved skills (e.g., door occupancy sign b or projector c).
- Ensure the final on-list matches exactly the required devices to avoid failure.

Current observations and environment feedback always override this skill.