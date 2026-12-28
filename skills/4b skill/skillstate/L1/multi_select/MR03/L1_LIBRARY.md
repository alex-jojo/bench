# L1 Skill Library

## MR03-001

The required devices for a training session with remote attendees and breakout groups include the projector (c) and shared whiteboard link (f). In cases where the group is large and remote attendees are present, the video conferencing terminal (d) is also enabled. Main lighting (a) and door occupancy sign (b) are consistently added in scenarios with remote participation, while background music (x) is included in large-group settings. However, the final on-list must match the task's exact requirements, as evidenced by the successful completion of R02 and R19, which required additional devices like decorative lights (y) and lectern amplification (e) based on the specific attributes of each booking.

## MR03-002

The Video conferencing terminal (d) is required for breakout groups and large meetings, as evidenced by both cases enabling it. Main lighting (a), door occupancy sign (b), and projector (c) are consistently enabled in all scenarios. The presence of lectern amplification (e) and shared whiteboard link (f) depends on whether a presentation is planned, as seen in case R10 (with presentation) and R18 (without). Decorative lights (y) are included in R18's final state but are not required based on the attributes. Background music (x) is incorrectly added in R10's final state, indicating a policy inconsistency. The fixed setup policy requires d, a, b, c, and e/f based on presentation, but the final ready states in both cases fail due to extraneous devices (x/y).

## MR03-003

The required devices are determined by the booking's attributes: training (true), remote_attendees (true), breakout_groups (true), and presentation (true). The projector (c) is needed for training and presentation, the video conferencing terminal (d) for remote attendees, the shared whiteboard link (f) for training, and the lectern amplification (e) for breakout groups. Devices like main lighting (a) and background music (x) are not consistently required across cases and are omitted unless explicitly needed by the context. The final on-list must include exactly these four devices to confirm the room is ready.

## MR03-004

The required device 'f' (Shared whiteboard link) is consistently enabled in both cases, indicating it is always necessary. For training sessions (R17), devices 'd' (Video conferencing terminal) and 'y' (Background music) are added for remote attendees, while for regular meetings (R08), 'c' (Projector) and 'e' (Lectern amplification) are required for presentations. Devices 'a' (Main lighting) and 'b' (Door occupancy sign) are universally enabled in both cases, suggesting they are always required. The presence of 'f' and 'd' aligns with remote_attendees and training attributes, while 'y' is specific to training. Breakout groups and large_meeting attributes are not explicitly tied to device inclusion in these cases, so their requirements remain unconfirmed based on the provided evidence.

## MR03-005

The required devices for a booking depend on the attributes: training (true requires video conferencing terminal 'd' and shared whiteboard link 'f'), breakout groups (true requires 'f'), presentation (true requires projector 'c' and lectern amplification 'e'), and large_meeting (true requires main lighting 'a' and door occupancy sign 'b'). Background music 'x' is added in some cases but not always required. Devices are enabled based on attribute combinations, with 'x' being a conditional addition.

## MR03-006

The required devices are determined by the attributes of the booking. For training sessions (training: true), the projector (d) and lectern amplification (e) are essential. Remote attendees (remote_attendees: true) necessitate the video conferencing terminal (d). Breakout groups (breakout_groups: true) require the shared whiteboard link (f). Background music (y) is consistently included in both cases, indicating it is always required. The final on-list after ready() in both cases includes a (Main lighting), b (Door occupancy sign), d, e, f, and y, suggesting these devices are always on. The reward for enabling y was 0 in both cases, but its inclusion in the final on-list confirms it is required, aligning with the fixed setup policy. The required devices are thus d, e, f, y, and a, b as always on, based on the observed patterns in the two cases.

## MR03-007

The required devices for the booking are always 'a' (Main lighting). Additional devices are enabled based on the following attributes: 'c' (Projector) when a presentation is planned, 'd' (Video conferencing terminal) when remote attendees or breakout groups are present, 'e' (Lectern amplification) when a presentation is planned, and 'f' (Shared whiteboard link) when a training session is occurring. These decisions are derived from historical patterns where 'a' is consistently enabled, and other devices are added according to the specified attributes in the request.

## MR03-008

Device 'b' (Door occupancy sign) is required when the booking includes a training session (training: true) and breakout groups (breakout_groups: true). This is supported by historical cases where these conditions were met, and 'b' was enabled in successful outcomes. However, 'b' is not always required in training sessions without breakout groups, as evidenced by cases where it was enabled but not necessary. The decision is based on the observed correlation between training, breakout groups, and the inclusion of 'b' in successful device lists, though the underlying policy may vary from direct attribute mappings.

## MR03-009

The projector (device 'c') is consistently required across all training bookings, as it is enabled in every successful case. Other devices are conditionally required based on attributes: main lighting ('a') and lectern amplification ('e') are always needed for presentations, video conferencing ('d') is required for remote attendees, and shared whiteboard links ('f') are needed for breakout groups. Breakout groups (true) require 'f', large meetings (true) require 'a' and 'e', and training sessions (true) necessitate 'c'. The fixed setup policy ensures 'c' is always enabled, while other devices are added based on specific attributes.

## MR03-010

The Video conferencing terminal (d) is required when the booking involves a training session with remote attendees or breakout groups. It is enabled in all cases where the request includes a training session and either remote attendees or breakout groups, as evidenced by the consistent reward of 1 for enabling 'd' in these scenarios. The device is not required in cases without training, remote participation, or breakout groups, as seen in some failed episodes where 'd' was omitted.

## MR03-011

The device 'e' (Lectern amplification) is required when any of the following conditions are true: a presentation is planned, a training session is occurring, the group is described as large, attendees will split into breakout groups, or remote attendees are present. This is supported by cases where 'e' was enabled in scenarios involving presentations (R01, R10, R16), training sessions (R04, R19, R20), large groups (R01, R08), breakout groups (R04, R09), or remote attendees (R05, R11). However, the device is not always required, as some cases with 'e' enabled still failed (e.g., R08), indicating that additional conditions or device combinations may be necessary for a successful booking.

## MR03-012

The required devices for the booking are determined by the attributes of the request. Main lighting (a) is always on. Video conferencing terminal (d) and shared whiteboard link (f) are required when breakout groups are true. Projector (c) is needed for training sessions or presentations. Lectern amplification (e) is required for breakout groups. Decorative lights (y) are included for large meetings. These devices are enabled based on the specific attributes of the booking, with the shared whiteboard link and video conferencing terminal being essential for breakout groups, and the projector and lectern amplification required for training or presentations.
