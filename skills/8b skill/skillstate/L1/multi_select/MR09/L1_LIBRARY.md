# L1 Skill Library

## MR09-001

The L1 skill for this bucket involves enabling the projector (device 'c') for all training sessions, as evidenced by cases R02, R05, and R15 where 'training' was true and 'c' was consistently enabled. The video conferencing terminal (device 'd') is required when remote attendees are present (e.g., R05), while the shared whiteboard link (device 'f') is needed for breakout groups (e.g., R15). Main lighting ('a') and door occupancy sign ('b') are always on, as seen in initial states. Decorative lights ('y') are added for training sessions, though task success was not achieved in any case, indicating possible additional requirements not captured by these patterns. Each device is enabled based on up to two attributes, with 'c' and 'd' tied to training and remote attendance respectively.

## MR09-002

For large meetings (large_meeting=true) with in-person attendance (remote_attendees=false) and no training (training=false), the required devices are main lighting (a), door occupancy sign (b), video conferencing terminal (d), and shared whiteboard link (f). Presentation (presentation=true) may require additional devices like projector (c), while breakout groups (breakout_groups=true) might influence whiteboard usage but do not add new core requirements. The fixed setup policy prioritizes foundational devices for large groups, with optional additions based on specific session attributes.

## MR09-003

The lectern amplification (device e) is always required for the room setup, regardless of the meeting attributes, as it was enabled in all observed cases and is part of the fixed setup policy. This device is consistently added during the booking process across different scenarios, indicating a universal requirement based on the venue's fixed policy rather than specific attributes like group size or remote attendance.

## MR09-004

The L1 skill for this bucket involves enabling the shared whiteboard link (device 'f') as a consistent requirement across all scenarios. Additional devices are conditionally enabled based on specific attributes: projectors ('c') and video conferencing terminals ('d') are used when a presentation is planned (presentation=true) and remote attendees are present (remote_attendees=true). Lectern amplification ('e') and background music ('x') are activated for training sessions (training=true) with remote participation. Door occupancy signs ('b') and main lighting ('a') are enabled in meetings without breakout groups (breakout_groups=false). The fixed setup policy ensures devices are toggled according to these patterns, with 'f' always required regardless of other factors.

## MR09-005

The L1 skill involves selecting devices based on specific attributes: large_meeting and remote_attendees trigger the Video conferencing terminal (d), training requires the Projector (c) and Lectern amplification (e), presentation necessitates Lectern amplification (e), breakout_groups activates the Shared whiteboard link (f), and large_meeting enables Background music (x). Main lighting (a) and Door occupancy sign (b) are always on. Devices are enabled sequentially, with feedback rewarding correct additions (reward=1) and penalizing incorrect ones (reward=0). The final ready() call confirms the correct set, but task_success remains hidden, requiring precise alignment with the fixed setup policy.

## MR09-006

In this bucket, enabling device 'y' (Decorative lights) is consistently applied across all three cases, regardless of specific attributes like group size, remote attendance, or training status. However, task success remains unachieved in all instances, suggesting that 'y' alone is insufficient and additional devices may be required based on the attributes. The pattern indicates 'y' is enabled universally, but the final configuration fails to meet the task criteria, highlighting a discrepancy between the observed actions and the required device set.

## MR09-007

The L1 skill for device selection involves enabling main lighting (a) always. For remote attendees, enable the video conferencing terminal (d). For presentations, activate the projector (c) and lectern amplification (e). Breakout groups require the shared whiteboard link (f), and training sessions necessitate the door occupancy sign (b). These decisions align with the observed patterns in historical cases, where devices are enabled based on specific attributes like remote attendance, presentation needs, breakout groups, and training sessions, ensuring the room is properly configured for the event.

## MR09-008

The L1 skill involves enabling the Door occupancy sign (device 'b') when there are remote attendees or a large group, as observed in 19 cases. Video conferencing terminal (device 'd') is consistently enabled for remote attendees, while projector (device 'c') is required for presentations. Training sessions often require additional devices like lectern amplification (device 'e') or shared whiteboard link (device 'f') when breakout groups are involved. The fixed setup policy dictates that 'b' is always required for remote attendance or large groups, with other devices enabled based on specific attributes like presentation, training, and breakout groups.

## MR09-009

The Projector (device 'c') is required when a presentation is planned, as evidenced by its consistent inclusion in successful setups across multiple cases. This pattern holds regardless of whether the meeting is a training session or a regular meeting, and irrespective of group size or breakout groups. The device is enabled in all instances where the 'presentation' attribute is true, aligning with the observed success in task completion when 'c' is included in the final on-list. However, its necessity is not tied to other attributes like remote attendance or breakout groups, as cases with varying combinations of these factors still required 'c' when a presentation was planned.

## MR09-010

The Video conferencing terminal (device 'd') is required when there are remote attendees or when the session is a training session with breakout groups. This is based on observed cases where enabling 'd' was part of successful setups in scenarios involving remote participation or training with breakout groups, even in the absence of remote attendees. The decision aligns with the policy that device requirements are determined by the attributes of the request, not by the device's name alone.

## MR09-011

Device 'e' (Lectern amplification) is required for all training sessions that include a presentation, regardless of group size or remote attendance. This is evidenced by cases R09, R10, and R19, where 'e' was enabled alongside other devices and confirmed as part of the required setup for successful task completion. The presence of a presentation and training status consistently correlates with 'e' being enabled, while attributes like group size or remote attendees do not override this requirement.

## MR09-012

The shared whiteboard link (f) is required when breakout groups are present, the video conferencing terminal (d) is needed for remote attendees, and the projector (c) is necessary for presentations. The door occupancy sign (b) is enabled when the group is large, and main lighting (a) is included as standard equipment. Confirm readiness after enabling these devices based on the specified attributes.
