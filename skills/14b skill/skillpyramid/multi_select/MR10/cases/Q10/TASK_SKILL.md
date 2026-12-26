# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a training session with breakout groups, large meeting size, and remote attendees.

## Possible Strategies
Determine required devices by cross-referencing booking attributes (remote_attendees, training, breakout_groups, large_meeting) with device requirements from historical records and retrieved skills, ensuring compliance with the fixed setup policy.

## Retrieved Lessons
- **enable-video-conferencing-for-remote-attendees**: Enables video conferencing terminal (d) when remote_attendees is true.
- **multi-select-mr10-r07**: Links training with breakout groups to device configuration needs, requiring main lighting (a) and door occupancy sign (b).
- **multi-select-mr10-r15**: Confirmed that training sessions with remote attendees require main lighting (a), door occupancy sign (b), video conferencing terminal (d), and lectern amplification (e).

## Execution Checklist
1. Enable device **d** (Video conferencing terminal) because `remote_attendees = true` [reuse skill: enable-video-conferencing-for-remote-attendees].
2. Enable device **a** (Main lighting) as required for training sessions.
3. Enable device **b** (Door occupancy sign) as required for training sessions with breakout groups.
4. Enable device **e** (Lectern amplification) based on historical evidence for training with remote attendees.
5. Confirm readiness by calling `ready()` after all required devices are enabled.

## Cautions
- Do not assume device requirements based solely on device names.
- The policy may require devices based on combinations of attributes (up to two).
- Historical records show that failed episodes do not identify missing devices.
- Avoid enabling devices not explicitly required by the current configuration (e.g., projector `c`, shared whiteboard `f`, background music `x`, decorative lights `y`).

Current observations and environment feedback always override this skill.