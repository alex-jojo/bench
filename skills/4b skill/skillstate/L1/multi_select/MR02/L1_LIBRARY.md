# L1 Skill Library

## MR02-001

The required devices for a booking are determined by the attributes: training (projector 'c') when true, breakout groups (whiteboard 'f') when true, large_meeting (video conferencing 'd') when true, and remote_attendees (video conferencing 'd') when true. Main lighting 'a' and door occupancy sign 'b' are always required. Projector 'c' is also enabled in cases without training if other conditions (like breakout groups) apply. Video conferencing 'd' is required for large groups or remote attendees. Whiteboard 'f' is needed for breakout groups. These decisions are based on observed patterns from two cases, where 'c' was enabled in both despite varying training status, and 'd' was enabled in the large group case.

## MR02-002

The required devices are determined by the booking attributes. 'd' (Video conferencing terminal) is always enabled for breakout groups and training sessions. 'a' (Main lighting) is always on. 'e' (Lectern amplification) is required for presentations. 'c' (Projector) and 'f' (Shared whiteboard link) are needed for presentations. 'b' (Door occupancy sign) is required for breakout groups. The final on-list must include 'a', 'd', and 'e' for all cases, with additional devices based on presentation and breakout group needs.

## MR02-003

The required device 'e' (Lectern amplification) is consistently enabled across all cases, indicating it is always necessary. Other devices depend on the booking attributes: training sessions require projectors (c), video conferencing terminals (d), and amplification (e). Breakout groups necessitate video conferencing (d) for remote collaboration, while remote attendees also require video conferencing (d). Presentation planning may add projectors (c), and small group sizes typically use lighting (a) and door signs (b). However, the exact required devices vary based on the combination of attributes, with 'e' being universally required regardless of other factors.

## MR02-004

The required devices depend on the attributes: 'training' (true) necessitates the shared whiteboard link (f), 'presentation' (true) requires the projector (c) or whiteboard (f), 'remote_attendees' (true) demands the video conferencing terminal (d), and 'large_meeting' (true) may require additional lighting (a) or amplification (e). Breakout groups (true) may also require the whiteboard (f). The on-list must include exactly these devices, confirmed by the 'ready' action, with no extra or missing devices. The whiteboard (f) is consistently enabled across cases, indicating its necessity for training or presentation scenarios, while other devices are added based on specific attributes.

## MR02-005

The required devices for a booking depend on the attributes: presentation (true), remote_attendees (true), large_meeting (true), and breakout_groups (false). Based on the catalog and historical records, the necessary devices are 'a' (Main lighting) for large meetings, 'c' (Projector) for the presentation, 'd' (Video conferencing terminal) for remote attendees, and 'f' (Shared whiteboard link) for the presentation. These devices are enabled based on the policy that associates these attributes with the required setup, as evidenced by case R01 and R10 where 'a', 'c', 'd', and 'f' were included in the on-list, though task success was not confirmed in all instances.

## MR02-006

The required devices for the booking depend on the attributes: 'y' (Background music) is always enabled in all cases, likely due to the need for ambient sound in training sessions or large meetings. 'a' (Main lighting) and 'b' (Door occupancy sign) are consistently required. 'd' (Video conferencing terminal) is enabled when remote_attendees or large_meeting is true. 'e' (Lectern amplification) is required for training sessions. 'c' (Projector) and 'f' (Shared whiteboard link) are added only when presentation is true. 'y' is included in all cases, suggesting it is a universal requirement despite not being explicitly tied to any attribute in the task definition.

## MR02-007

The required device 'a' (Main lighting) is always enabled in training sessions, as evidenced by all successful case outcomes where 'a' was present in the final on-list. This pattern holds across varying conditions (e.g., large/small groups, remote/in-person attendance, presentations, and breakout groups), indicating that 'a' is consistently required for training bookings. Other devices (e.g., 'c' for Projector, 'd' for Video conferencing terminal) are conditionally enabled based on specific attributes like presentations or remote attendees, but 'a' is universally required when 'training' is true.

## MR02-008

The Door occupancy sign (device 'b') is always required for all bookings. Additional devices are selected based on the following attributes: if a presentation is planned, the projector (c) and shared whiteboard link (f) are required; if remote attendees are present, the video conferencing terminal (d) is required; if it's a training session, the lectern amplification (e) is required; for large meetings, the shared whiteboard link (f) is required; and for breakout groups, the video conferencing terminal (d) is required. The device 'b' is consistently enabled in all successful cases, indicating its universal necessity.

## MR02-009

The required devices for the booking are determined by the attributes of the request. The projector (c) is always required. For training sessions with a presentation, main lighting (a) and door occupancy sign (b) are enabled when the group is large. Video conferencing terminal (d) is required if remote attendees are present, and lectern amplification (e) is needed for presentations. Shared whiteboard link (f) is required for training sessions. Breakout groups necessitate additional devices like video conferencing terminal (d) and lectern amplification (e). The final on-list must include exactly these devices as confirmed by successful case outcomes, with the projector (c) consistently enabled across all scenarios.

## MR02-010

The required devices are determined by the booking attributes: Video conferencing terminal (d) is always required for training sessions. Projector (c) and Lectern amplification (e) are required for presentations. Main lighting (a) and Door occupancy sign (b) are required for large meetings. Shared whiteboard link (f) is required for breakout groups. These devices are enabled based on the specific attributes of the booking, with the video conferencing terminal (d) consistently required in successful training cases, and other devices added according to the presence of presentations, large meetings, or breakout groups.

## MR02-011

The device 'e' (Lectern amplification) is required when the booking involves a training session (training = true) or a presentation (presentation = true). It is also enabled in cases where the group is large (large_meeting = true) and remote attendees are present (remote_attendees = true), even if breakout groups are not planned. However, 'e' is not required for regular meetings without training or presentations. The device is always enabled during training sessions, regardless of presentation status, and is critical for ensuring audio support in large, remote-attended sessions.

## MR02-012

The Shared whiteboard link (f) is required when breakout_groups is true and remote_attendees is true, as evidenced by cases where these attributes were present and 'f' was enabled in successful or partially successful episodes. This device is consistently enabled in scenarios with breakout groups and remote attendees, aligning with the policy that device names do not strictly dictate requirements but are selected based on contextual attributes. In cases where breakout_groups and remote_attendees are true, 'f' is a necessary component of the on-list, as seen in R02, R07, R14, and R19, even when other attributes like presentation vary.
