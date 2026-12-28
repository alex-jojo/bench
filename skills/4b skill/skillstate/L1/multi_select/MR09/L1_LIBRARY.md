# L1 Skill Library

## MR09-001

The required devices depend on the booking attributes: training, breakout groups, and remote attendees. For training sessions (training=true), the projector (c) is always required. If breakout groups (true), the projector (c) and shared whiteboard link (f) are needed. For remote attendees (true), the video conferencing terminal (d) is required. Large meetings (large_meeting=true) add the background music (x) and decorative lights (y). However, the final on-list must include exactly the required devices as confirmed by the task_success, with no extras or missing items.

## MR09-002

The required devices are determined by the attributes: presentation (projector 'c' and shared whiteboard 'f'), large_meeting (main lighting 'a' and door occupancy sign 'b'), breakout_groups (video conferencing terminal 'd'), and remote_attendees (video conferencing terminal 'd'). For a large meeting with a presentation, 'a', 'b', 'c', 'f' are required. If breakout groups are needed, 'd' is added. Remote attendees also require 'd'. Training sessions (not applicable here) might require 'e', but no evidence supports its inclusion. The final on-list must include exactly these devices as per the attributes, with 'd' being conditionally required based on breakout groups or remote attendance.

## MR09-003

The required device 'e' (Lectern amplification) is always enabled when breakout groups are true, as evidenced by its inclusion in all three cases. Other devices depend on the attributes: 'c' (Projector) is required for presentations, 'd' (Video conferencing terminal) is needed for remote attendees, and 'y' (Background music) is used in breakout groups. Training sessions require 'c' and 'd' if presentations are planned, while large meetings may necessitate 'a' (Main lighting) and 'b' (Door occupancy sign). The device 'e' is consistently enabled in all cases where breakout groups are true, aligning with the policy's requirement to enable it in such scenarios.

## MR09-004

The required device is 'f' (Shared whiteboard link) in all cases, as it is always enabled in the provided scenarios. Additional devices are required based on the attributes: 'c' (Projector) for presentations or large meetings, 'd' (Video conferencing terminal) for remote attendees or large meetings, 'e' (Lectern amplification) for training sessions, and 'a' (Main lighting) and 'b' (Door occupancy sign) are always required. These selections align with the observed patterns in the historical records, where 'f' is consistently enabled, and other devices are added based on the specific attributes of the booking request.

## MR09-005

The required devices are determined by the following conditions: Main lighting (a) and door occupancy sign (b) are always required for large meetings. Video conferencing terminal (d) is needed for remote attendees. Projector (c) and lectern amplification (e) are required for training sessions or presentations. Shared whiteboard link (f) and background music (x) are mandatory for large meetings. These selections align with the venue's fixed setup policy, ensuring all necessary equipment is enabled based on the specified attributes, with no device left off in a successful booking.

## MR09-006

The required devices for the booking are determined by the venue's fixed setup policy, which consistently includes devices 'a' (Main lighting), 'b' (Door occupancy sign), 'c' (Projector), 'd' (Video conferencing terminal), 'e' (Lectern amplification), and 'y' (Decorative lights) across all cases. These devices are enabled regardless of specific attributes like presentation, remote attendees, or breakout groups, as evidenced by the final ready states in all three cases (R05, R11, R15), where 'y' is added in every step and remains in the on-list. The policy prioritizes a standardized setup, ensuring these devices are always enabled to meet the venue's predefined requirements, even when attributes suggest alternative configurations.

## MR09-007

The required devices for a booking are determined by the attributes of the request. Main lighting (a) is always required. Video conferencing terminal (d) is enabled when remote_attendees or training is true. Projector (c) is enabled for presentation or training. Shared whiteboard link (f) is enabled for presentation, training, or breakout_groups. Lectern amplification (e) is enabled for presentation. Background music (x) is enabled for large_meeting. Decorative lights (y) are enabled for presentation. Each device is enabled based on the specific combination of attributes, with no device required beyond these conditions.

## MR09-008

The required devices for a booking are determined by the attributes: presentation (projector 'c' and lectern amplification 'e' when true), remote_attendees (video conferencing terminal 'd' when true), training (additional devices like 'f' or 'x' for collaboration), large_meeting (more devices like 'a' for lighting), and breakout_groups (devices like 'f' for whiteboards). Device 'b' (door occupancy sign) is frequently enabled across cases but is not directly tied to any specific attribute, suggesting it may be a baseline requirement. Devices are enabled based on the observed patterns in historical outcomes, with 'b' consistently appearing in successful cases, though its necessity is not explicitly defined by the attributes.

## MR09-009

The required devices are determined by the presence of a presentation (projector 'c' and video conferencing terminal 'd'), training (lectern amplification 'e'), breakout groups (shared whiteboard link 'f'), and always required devices 'a' (main lighting) and 'b' (door occupancy sign). Projector 'c' and video conferencing terminal 'd' are enabled when a presentation is planned. Lectern amplification 'e' is required for training sessions. Shared whiteboard link 'f' is needed for breakout groups. Main lighting 'a' and door occupancy sign 'b' are always enabled. These selections align with the observed patterns in successful cases, where 'c' and 'd' are enabled for presentations, 'e' for training, 'f' for breakout groups, and 'a' and 'b' are consistently on.

## MR09-010

The video conferencing terminal (d) is required in all training sessions with remote attendees or large groups. It is consistently enabled in successful cases where training is true, remote_attendees is true, or large_meeting is true. Additional devices like the projector (c) and lectern amplification (e) are enabled when training is true and a presentation is planned. Breakout groups (breakout_groups true) do not require additional devices beyond the video conferencing terminal in successful outcomes. The terminal is always enabled in cases with training, remote participation, or large groups, aligning with the fixed setup policy.

## MR09-011

The required devices for a training session with remote attendees and a presentation are main lighting (a), door occupancy sign (b), projector (c), video conferencing terminal (d), and lectern amplification (e). These devices are enabled based on the attributes: training is true, remote_attendees is true, and presentation is true. The device catalog and historical cases confirm that these five devices are necessary for the task, as seen in successful outcomes where the on-list included all five. Other devices like shared whiteboard link (f) or background music (x) are not consistently required across cases and are not included in the final on-list for successful completions.

## MR09-012

The shared whiteboard link (f) is always required, as evidenced by its consistent enablement in all cases. Additional devices depend on the attributes: projector (c) is required for training sessions, video conferencing terminal (d) for remote attendees or breakout groups, and lectern amplification (e) for presentations. Breakout groups necessitate the whiteboard link (f), while large meetings require additional lighting (a) or background music (x). Device 'f' is universally enabled, and other devices are added based on the presence of training, remote attendance, or breakout groups, as seen in cases R13 and R14 where 'f' was enabled alongside other devices for training and breakout scenarios.
