# L1 Skill Library

## MR06-001

The L1 skill determines required devices based on booking attributes. For training sessions (training=True), the projector (c) is always required. Remote attendees (remote_attendees=True) necessitate the video conferencing terminal (d). Breakout groups (breakout_groups=True) require the shared whiteboard link (f). Large meetings (large_meeting=True) also require the whiteboard (f). Other devices like main lighting (a), door sign (b), and background music (x) are conditionally enabled based on meeting type, while decorative lights (y) are added for remote sessions. The policy ensures devices are enabled according to attribute combinations, with no device required beyond these conditions.

## MR06-002

The required devices depend on the meeting attributes: presentation, remote_attendees, training, large_meeting, and breakout_groups. For breakout_groups (true), the video conferencing terminal (d) is always required. For presentation (true), the projector (c) is needed. Training (true) requires the shared whiteboard link (f) and lectern amplification (e). Large_meeting (true) necessitates the projector (c). Background music (x) is added for breakout_groups, and decorative lights (y) are included for training sessions. The video conferencing terminal (d) is enabled in all cases where breakout_groups is true, while other devices are conditionally required based on the specific attributes.

## MR06-003

The required devices are determined by the attributes: if a presentation is planned, projector (c), whiteboard (f), and lectern amplification (e) are required. If remote attendees are present or breakout groups are needed, video conferencing terminal (d) is required. For large meetings, background music (x) is added. Main lighting (a) is always required. Door occupancy sign (b) is not required unless specified. Devices are enabled based on these conditions, with the final on-list confirmed via the 'ready()' action.

## MR06-004

The required devices are determined by the attributes: 'a' (Main lighting) is always on. 'f' (Shared whiteboard link) is required when a presentation is planned. 'd' (Video conferencing terminal) is required when remote_attendees is true or training is true. 'c' (Projector) and 'e' (Lectern amplification) are required when a presentation is planned. 'b' (Door occupancy sign) is required when large_meeting is true or remote_attendees is true. These conditions ensure all necessary devices are enabled for the booking's specific attributes.

## MR06-005

The required devices for a booking depend on the attributes: training sessions require a projector (c) and video conferencing terminal (d) for remote attendees, while large meetings may need additional devices like shared whiteboard link (f). Background music (x) is added in cases with remote attendees or training sessions. The fixed setup policy ensures devices like main lighting (a) and door occupancy sign (b) are always enabled. Breakout groups (true) require whiteboard link (f) for each group, but this is not always necessary. The final on-list must include exactly the required devices, with x added in scenarios involving remote attendance or training, and other devices based on meeting size and type.

## MR06-006

The required devices for a booking are determined by the attributes: presentation (true), remote_attendees (true), training (true), large_meeting (true), and breakout_groups (true). Background music (y) is consistently enabled across all cases, likely due to its role in accommodating remote attendees or training sessions. Projector (c) and lectern amplification (e) are enabled when a presentation is planned. Video conferencing terminal (d) is required for remote attendees or training sessions. Whiteboard link (f) is needed for training or breakout groups. Main lighting (a) is enabled for large meetings. Door occupancy sign (b) and shared whiteboard link (f) are included in some cases based on specific attributes, but their necessity is not strictly tied to the attributes alone. The final on-list must include exactly these devices as determined by the attributes, with background music (y) always enabled.

## MR06-007

The required devices are determined by the attributes of the booking. Main lighting (a) is always enabled. Projector (c) and lectern amplification (e) are required if a presentation is planned. Video conferencing terminal (d) is needed if remote attendees are present. Shared whiteboard link (f) is required for training sessions. Breakout groups (if true) may require additional devices, but the primary requirement is to enable a, c, d, e, and f based on the attributes. Main lighting (a) is always required, while other devices are conditional on the booking's specific attributes.

## MR06-008

The required devices are 'b' (Door occupancy sign), 'c' (Projector), 'd' (Video conferencing terminal), 'e' (Lectern amplification), and 'f' (Shared whiteboard link). 'b' is always required for any meeting. 'c' is needed for presentations, 'd' for remote attendees, 'e' for presentations, and 'f' for training sessions. 'a' (Main lighting) is also required in all cases, though it is not explicitly tied to attributes in the policy. The device 'y' (Decorative lights) is optional and not included in successful outcomes, indicating it is not required for the task.

## MR06-009

The required device is 'c' (Projector) for all bookings where a presentation is planned. Additional devices are enabled based on specific attributes: 'd' (Video Conferencing Terminal) when remote attendees are present, 'f' (Shared Whiteboard Link) for training sessions or breakout groups, 'a' (Main Lighting) for large meetings, and 'b' (Door Occupancy Sign) for in-person events. The projector is always required due to the consistent presence of a presentation in all cases, while other devices are conditionally enabled based on the organizer's specified attributes.

## MR06-010

The video conferencing terminal (d) is required when remote_attendees is true. The projector (c) is required when presentation is true. The door occupancy sign (b) is required when large_meeting is true. The main lighting (a) is required when training is true. The lectern amplification (e) is required when presentation is true. The shared whiteboard link (f) is required when training is true. Background music (x) and decorative lights (y) are not consistently required but may be added in certain contexts based on the organizer's preferences.

## MR06-011

The device 'e' (Lectern amplification) is required when a presentation is planned (presentation = true) and the booking is for a training session (training = true). It is also needed when attendees will split into breakout groups (breakout_groups = true). In cases where remote attendees are present (remote_attendees = true), 'e' is often enabled alongside other devices like the projector (c) and whiteboard link (f) to support audio amplification for hybrid settings. However, 'e' is not required for small groups (large_meeting = false) without a presentation or training session. The device is always enabled in training sessions with a presentation, regardless of group size or remote participation.

## MR06-012

The Shared whiteboard link (f) is required when breakout_groups is true, as it is consistently enabled in all cases where attendees split into smaller groups. Additionally, other devices like the projector (c) are required for training sessions with presentations, and the door occupancy sign (b) or lectern amplification (e) may be needed based on remote_attendees and training attributes. The fixed policy ensures 'f' is always enabled in breakout scenarios, while other devices are determined by the specific combination of attributes.
