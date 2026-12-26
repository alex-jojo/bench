# Meeting Device Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings with remote attendees (remote_attendees = true) using attribute-driven rules while ensuring foundational lighting is activated.

## Possible Strategies
1. Activate main lighting as a foundational requirement
2. Enable video conferencing terminal for remote attendees
3. Verify no extraneous devices are enabled
4. Confirm room readiness through final validation

## Retrieved Lessons
- **meeting-attribute-based-device-configuration**: Emphasizes attribute-driven device selection, particularly enabling video conferencing terminal (d) when remote_attendees is true.
- **enable-main-lighting-on-room-ready**: Establishes lighting as foundational requirement for all meeting types.
- **multi-select-mr07-r03**: Confirms video conferencing terminal (d) is required when remote_attendees is true.

## Execution Checklist
1. [reuse skill: enable-main-lighting-on-room-ready] to activate device "a" (Main lighting)
2. Enable device "d" (Video conferencing terminal) using enable_device("d")
3. Verify on-list contains exactly ["a", "d"] before calling ready()
4. Do not enable any other devices as no other attributes are true (presentation = false, training = false, large_meeting = false, breakout_groups = false)

## Cautions
- Do not assume device requirements based solely on device names (e.g., "video conferencing terminal" is only required when remote_attendees is true)
- Verify attribute combinations explicitly in policy (only remote_attendees is true in this case)
- Avoid enabling devices for attributes not explicitly indicated (e.g., no need for projector, lectern amplification, etc.)

Current observations and environment feedback always override this skill.