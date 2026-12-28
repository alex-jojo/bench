# L1 Skill Library

## MR12-001

The required devices are determined by the booking attributes: 'c' (Projector) is always required for training sessions and large meetings with breakout groups. 'd' (Video conferencing terminal) is required when remote_attendees is true. 'f' (Shared whiteboard link) is required for training sessions, and 'e' (Lectern amplification) is required for training sessions with breakout groups. 'a' (Main lighting) and 'b' (Door occupancy sign) are always on. These decisions align with the observed patterns in the case outcomes, where 'c' is enabled in all cases, and other devices are added based on the specific attributes of the booking request.

## MR12-002

The required devices are determined by the booking attributes: training sessions necessitate the video conferencing terminal (d), presentations require the projector (c) and shared whiteboard link (f), and all meetings require main lighting (a) and door occupancy sign (b). Breakout groups or remote attendees may also require d. Lectern amplification (e) is needed for presentations. Background music (x) is optional. Decorative lights (y) are not required based on observed cases. Devices are enabled one at a time, with the final on-list must match exactly the required set as per the attributes.

## MR12-003

The device 'e' (Lectern amplification) is required when breakout_groups is true, as evidenced by its consistent inclusion in all valid steps across cases R10, R15, and R18. Additionally, the projector (c) and whiteboard link (f) are enabled in cases where training is true and breakout_groups is true, while 'd' (Video conferencing terminal) is included in cases with remote_attendees. The required devices depend on the attributes: training, breakout_groups, and presentation, with 'e' being a mandatory component in all scenarios involving group splitting, as confirmed by the final on-lists in successful episodes.

## MR12-004

The required devices for the booking are 'a' (Main lighting), 'b' (Door occupancy sign), and 'f' (Shared whiteboard link). Device 'f' is consistently enabled across all cases, indicating it is always required. Devices 'a' and 'b' are present in all scenarios, reflecting their universal necessity. Other devices like 'c' (Projector), 'd' (Video conferencing terminal), 'e' (Lectern amplification), and 'y' (Background music) are conditionally enabled based on specific attributes such as presentations, breakout groups, or remote attendees, but are not universally required. The policy mandates that 'f' is always on, while 'a' and 'b' are also always required, ensuring the room is ready for any booking scenario.

## MR12-005

The L1 skill determines that the 'x' (Background music) device is enabled in both cases (R08 and R09) but is not always required, as evidenced by its addition in step/4 of both cases. Required devices depend on attributes: large_meeting (true in both) necessitates projector (c) and video conferencing (d), training (true in R09) requires lectern amplification (e), and breakout_groups (true in R08) adds video conferencing (d). The on-list includes 'a' (lighting), 'b' (sign), and 'f' (whiteboard) in R08, while 'e' (amplification) replaces 'f' in R09. The final ready state in R08 includes c and d, while R09 includes e and d, but both fail task_success, indicating incomplete device selection. 'x' is added in both cases but not always required, as shown by the 0 reward for its enable in step/4.

## MR12-006

The device 'y' (Background music) is consistently enabled in both cases when a presentation is planned, as evidenced by its inclusion in the final on-list for R05 and R17. In R05 (small group, training session, presentation), 'y' was added during the enable_device action with a reward of 0, while in R17 (large group, no training, presentation), 'y' was also enabled with a reward of 0. The pattern suggests 'y' is required for presentations regardless of other attributes. Other devices (e.g., 'a' for lighting, 'c' for projector) vary based on training and meeting type, while 'f' (whiteboard link) appears in R17 but not R05. The policy indicates that device requirements are determined by attributes like presentation, not device names, and 'y' is always enabled when a presentation is planned, as seen in both cases.

## MR12-007

The required device 'a' (Main lighting) is always enabled in successful cases. Additional devices are conditionally enabled based on the request attributes: 'c' (Projector) and 'd' (Video conferencing terminal) are required for training sessions, presentations, or remote attendees. 'e' (Lectern amplification) and 'f' (Shared whiteboard link) are added when a presentation is planned. 'x' (Background music) or 'y' (Decorative lights) may be needed for large groups, but their inclusion depends on the specific request. 'b' (Door occupancy sign) is often enabled, but its necessity is context-dependent. The key is to enable 'a' first, then add other devices based on the five attributes (training, presentation, remote_attendees, large_meeting, breakout_groups) to ensure the on-list matches the required configuration.

## MR12-008

The Door occupancy sign (device 'b') is always required, as it was enabled in every action step across all cases. Other devices are enabled based on the presence of training, presentation, breakout groups, and remote attendees. For example, devices like the projector ('c') and video conferencing terminal ('d') are enabled when a training session is planned and breakout groups are required. The shared policy ensures that 'b' is always on, while other devices are added according to the specific attributes of the booking, such as training sessions requiring additional equipment like the lectern amplification ('e') or shared whiteboard link ('f').

## MR12-009

The required devices for the booking are determined by the presence of a presentation, remote attendees, training, and breakout groups. The projector (c) is always required when a presentation is planned. The video conferencing terminal (d) is required when remote attendees are present. The shared whiteboard link (f) is required for training sessions. Additionally, main lighting (a) and door occupancy sign (b) are enabled for in-person meetings, while the lectern amplification (e) is used in training sessions with presentations. The policy ensures that devices are enabled based on these attributes, with the projector (c) being a consistent requirement for presentations, and other devices added as needed based on the specific meeting configuration.

## MR12-010

The Video conferencing terminal (d) is required when remote_attendees is true, as it is enabled in all cases involving remote participation. The Projector (c) is required when presentation is true, as it is enabled in cases with planned presentations. The Shared whiteboard link (f) is required when there is a presentation and breakout groups, as seen in cases where both attributes are true. These patterns are derived from the consistent enablement of devices in scenarios matching the specified attributes, with 'd' being universally required for remote attendees and 'c' for presentations.

## MR12-011

The required devices are determined by the meeting attributes: 'e' (Lectern amplification) is needed when there is a training session or presentation. 'd' (Video conferencing terminal) is required for remote attendees. 'a' (Main lighting) and 'b' (Door occupancy sign) are needed for large meetings. 'c' (Projector) is required for presentations. 'e' is consistently enabled in successful cases, but its necessity is tied to training or presentation attributes, not solely to device name.

## MR12-012

The Shared whiteboard link (f) is always required when a training session is planned (training = true) and breakout groups are expected (breakout_groups = true). The video conferencing terminal (d) is required when remote attendees are present (remote_attendees = true). Main lighting (a) and door occupancy sign (b) are always required. Projector (c) and background music (x) are not required in standard scenarios and are only enabled in cases where they were explicitly added, leading to failed outcomes in some cases. The on-list must include exactly the required devices based on the conditions, with no extra devices.
