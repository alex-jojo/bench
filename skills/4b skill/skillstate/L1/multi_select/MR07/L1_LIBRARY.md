# L1 Skill Library

## MR07-001

The required devices depend on the booking attributes: training sessions necessitate the projector (c) and shared whiteboard link (f), while breakout groups require the projector (c). Large meetings add the video conferencing terminal (d) and lectern amplification (e). Remote attendees mandate the video conferencing terminal (d), and presentations require the projector (c). The main lighting (a) and background music (x) are always enabled, but decorative lights (y) are optional. Devices are enabled based on attribute intersections, with training and breakout groups being the most critical factors. The final on-list must include exactly the required devices, as confirmed by the task_success metric in case outcomes.

## MR07-002

The required devices are determined by the booking attributes: projector (c) is needed for presentations, video conferencing (d) for breakout groups, and whiteboard (f) for training sessions. Main lighting (a) is always required. Video conferencing (d) is also needed for large meetings. The device catalog's options do not strictly map to attributes, so decisions are based on observed patterns in the cases. For example, in training sessions with breakout groups, d is enabled, but in meetings without remote attendees, d is not required. The final on-list must include exactly the required devices, with rewards indicating valid steps (non-zero) and feedback clarifying necessary choices.

## MR07-003

When breakout_groups is true, enable device 'e' (Lectern amplification) as it is required for small group settings. If a presentation is planned, add device 'f' (Shared whiteboard link) to support collaborative tools. In the case where breakout groups are true and no presentation is planned, 'e' is necessary, while 'f' is optional. The example shows that enabling 'e' aligns with breakout group requirements, but the final on-list including 'f' led to task failure, indicating 'f' may not be required in this context. Use 'e' for breakout groups and 'f' only if a presentation is planned.

## MR07-004

Enable device 'f' (Shared whiteboard link) when the booking is a training session (training is true) or when a presentation is planned (presentation is true), as these scenarios require a shared whiteboard link for collaboration and remote participation. This is supported by case outcomes where 'f' was consistently enabled in training sessions (R10, R12) and when presentations were planned (R12, R16), despite varying remote_attendees and large_meeting conditions. The device was added in all three cases, indicating its necessity for collaborative tools in training and presentation contexts, even when other attributes like breakout_groups or remote_attendees were not explicitly required.

## MR07-005

The required devices are determined by the attributes: 'a' (Main lighting) and 'b' (Door occupancy sign) are always required. 'd' (Video conferencing terminal) is needed when remote_attendees is true. 'f' (Shared whiteboard link) is required for training sessions. 'e' (Lectern amplification) and 'x' (Background music) are required for breakout_groups. 'y' (Decorative lights) is needed when the group is small (large_meeting is false). These decisions are based on historical case outcomes where 'd' was enabled for remote attendees, 'f' for training, 'e' and 'x' for breakout groups, and 'y' for small groups.

## MR07-006

The required devices are determined by the booking attributes. For training sessions with remote attendees, the video conferencing terminal (d) is required. Breakout groups necessitate the shared whiteboard link (f). Background music (y) is enabled in scenarios with remote attendance or breakout groups. Projector (c) and lectern amplification (e) are required for presentations. Large meetings may require additional devices like main lighting (a) or door occupancy sign (b), but these are not universally mandated. The device catalog's names do not strictly dictate requirements, and 'y' is added based on observed patterns in multiple cases, though not always required.

## MR07-007

The task requires enabling device 'a' (Main lighting) in all cases, as it was consistently enabled in successful outcomes and rewarded in every step. Other devices depend on specific attributes: 'd' (Video conferencing terminal) is required when remote attendees are present, 'e' (Lectern amplification) is needed for presentations, and 'f' (Shared whiteboard link) is used in training sessions. However, 'a' is always required regardless of other factors, as evidenced by its consistent inclusion in successful device lists and immediate reward for enabling it.

## MR07-008

The Door occupancy sign (device b) is always required in successful bookings, as it is enabled in all cases where the task is completed. Other devices are required based on the attributes: projector (c) for presentations, video conferencing terminal (d) for remote attendees, shared whiteboard link (f) for training sessions, and additional devices for large meetings or breakout groups. Device b is a fixed requirement regardless of the specific attributes, as it is consistently enabled in all successful scenarios.

## MR07-009

The required devices are determined by the attributes of the booking. Projector (c) is required for any presentation. Video conferencing (d) is needed when remote attendees are present. Whiteboard link (f) is required for training sessions or breakout groups. Main lighting (a) and door sign (b) are necessary for large meetings. Lectern amplification (e) is required for presentations. These devices are enabled based on the specific combination of attributes in the booking request, ensuring all necessary equipment is activated for the event type and size.

## MR07-010

The required devices are Main lighting (a), Door occupancy sign (b), Video conferencing terminal (d), and Lectern amplification (e) in all cases. When a presentation is planned, the Projector (c) is also required. Additionally, if the booking involves a training session and a presentation, the Shared whiteboard link (f) is necessary. For breakout groups, the Shared whiteboard link (f) is also required.

## MR07-011

The device 'e' (Lectern amplification) is required when a presentation is planned. This is supported by cases where 'e' was enabled in successful episodes with a presentation, and absent in cases without a presentation. The device is also frequently enabled in training sessions with presentations, aligning with the need for amplification during presentations. However, enabling 'e' in the absence of a presentation (e.g., case R10) led to failed outcomes, confirming that 'e' is conditionally required only when a presentation is planned.

## MR07-012

The Shared whiteboard link (f) is required when the booking is a training session (training = true), breakout groups are planned (breakout_groups = true), or remote attendees are present (remote_attendees = true). This is supported by historical cases where 'f' was enabled in training sessions, breakout group scenarios, and remote attendance setups, aligning with the policy that 'f' is consistently added in these conditions. The device is not required in cases without training, without breakout groups, or without remote attendees, as evidenced by scenarios where 'f' was not included in the final on-list when these attributes were false.
