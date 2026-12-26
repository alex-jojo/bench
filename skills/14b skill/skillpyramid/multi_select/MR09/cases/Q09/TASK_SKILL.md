# Configure Training Room Devices for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for large training sessions by enabling required devices based on attributes like training and large_meeting, ensuring exact device set matches policy.

## Possible Strategies
Determine required devices by evaluating training and large_meeting attributes against device policy, enabling them sequentially before confirming readiness.

## Retrieved Lessons
- enable-video-conferencing-when-remote: Demonstrates conditional device activation based on remote_attendees attribute
- multi-select-mr09-r04: Shows handling of large meetings with training context
- multi-select-mr09-r05: Confirms that training sessions require projector (c) and lectern amplification (e) even without presentations

## Execution Checklist
1. Enable device `a` (Main lighting) for large meetings (large_meeting = true)
2. Enable device `b` (Door occupancy sign) for large meetings (large_meeting = true)
3. Enable device `c` (Projector) for training sessions (training = true)
4. Enable device `e` (Lectern amplification) for training sessions (training = true)
5. Confirm no remote attendees (remote_attendees = false) before excluding video conferencing terminal (d)
6. Verify final on-list contains exactly a, b, c, e
7. Call ready() to confirm room readiness

## Cautions
- Do not assume device requirements based on names alone; strictly follow policy evaluation against attributes
- Verify no remote attendees before excluding video conferencing
- Ensure no extraneous devices are enabled (e.g., f, d, x, y)
- Use only the enable_device and ready commands as available in the action space

Current observations and environment feedback always override this skill.