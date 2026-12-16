# L1 Skill Library

## MR04-001

The L1 skill involves enabling devices based on the combination of attributes in the booking request. In cases where a presentation and breakout groups are planned (e.g., R12), devices like the projector (c) and video conferencing terminal (d) are enabled, though task success was not achieved, suggesting additional or different devices may be required. Conversely, for training sessions with remote attendees (e.g., R13), the video conferencing terminal (d) is enabled, and the projector (c) is also activated, but the final setup failed to meet requirements. The feedback rewards indicate that enabling 'c' sometimes yields points (R13) but not always (R12), highlighting variability in device necessity based on attribute interactions. The process emphasizes systematic device activation according to the fixed setup policy, with the final 'ready' call confirming the correct on-list of devices, though task_success remains elusive in both cases.

## MR04-002

The L1 skill involves enabling the Video conferencing terminal (device 'd') as an initial step for large in-person meetings with presentations, regardless of breakout groups. However, additional devices like the Projector ('c') and Decorative lights ('y') are required when breakout groups are present, while the Shared whiteboard link ('f') is added in non-breakout scenarios. Enabling 'd' alone does not guarantee success, as both cases with reward 0 showed varying final device sets, emphasizing that breakout_groups (true) and other attributes (presentation, large_meeting) drive additional device requirements beyond the initial 'd' enablement.

## MR04-003

For training sessions, the required devices are consistently a (Main lighting), b (Door occupancy sign), d (Video conferencing terminal), e (Lectern amplification), f (Shared whiteboard link), and y (Decorative lights), regardless of whether a presentation is planned or breakout groups are used. This pattern holds across cases where training is true, with no variation in the required device set despite differing values for presentation and breakout_groups. Enabling device e (Lectern amplification) in the first step of both cases did not yield a reward, but it was included in the final on-list, indicating it is always required for training sessions. The fixed setup policy ensures identical device requirements for training bookings, irrespective of other attributes.

## MR04-004

In the task of selecting required devices for a room booking, the L1 skill involves enabling devices based on the attributes of the meeting. The analysis of three cases (R09, R10, R11) shows that the device 'f' (Shared whiteboard link) was consistently enabled but did not contribute to task success, as all episodes resulted in a reward of 0 and task_success as false. This suggests 'f' is not a required device under the observed conditions. The fixed setup policy includes 'a' (Main lighting), 'b' (Door occupancy sign), and 'd' (Video conferencing terminal) as baseline devices. Additional devices like 'e' (Lectern amplification) or 'x' (Background music) are enabled when a presentation is planned, while 'y' (Decorative lights) is used in cases without remote attendees. The pattern indicates that training sessions and the presence of a presentation influence device selection, but 'f' does not align with the required setup based on the observed outcomes. The skill requires evaluating attributes like training, presentation, and remote attendance to determine the correct device configuration, with 'f' being an unnecessary addition in all cases.

## MR04-005

Enabling device 'x' (Background music) is consistently attempted across all cases, but its reward varies (0, 2, 0), indicating it may not be a reliable requirement. Devices 'a' (Main lighting) and 'b' (Door occupancy sign) are enabled in cases with remote attendees (R08, R09), while 'c' (Projector) and 'd' (Video conferencing terminal) are enabled when presentation or remote attendance is required. However, the final task success is not achieved, suggesting additional devices like 'f' (Shared whiteboard link) may be required for breakout groups, though this is not consistently reflected in the outcomes. The policy appears to depend on multiple attributes, but the exact conditions for each device remain ambiguous based on the observed patterns.

## MR04-006

The L1 skill for this bucket involves enabling devices based on specific attributes. When a presentation is planned or remote attendees are present, the Video conferencing terminal (d) is required. Decorative lights (y) are always enabled. Main lighting (a) and Door occupancy sign (b) are activated for training sessions. Lectern amplification (e) is needed for presentations, while the Shared whiteboard link (f) is required when breakout groups are formed. These patterns are derived from historical cases where devices were enabled in alignment with the attributes, ensuring the room setup meets the session's needs.

## MR04-007

The L1 skill involves enabling the Main lighting (device 'a') as the first required device in all cases. Additional devices are selected based on the attributes: if a presentation is planned, enable the Video conferencing terminal (d) or Projector (c); if remote attendees are present, enable d; for training sessions, enable Lectern amplification (e); for breakout groups, enable Shared whiteboard link (f); and for large meetings, enable Background music (x) or Decorative lights (y). The final step confirms readiness with the ready() call, ensuring the on-list contains exactly the required devices as determined by these conditions.

## MR04-008

The Door occupancy sign (device 'b') is required when remote_attendees is true or breakout_groups is true. It is also enabled in training sessions regardless of other attributes. The device is consistently part of successful setups in scenarios involving remote participation or group splitting, but its necessity is not solely tied to these factors. Observations show that enabling 'b' is a critical step in most successful configurations, though additional devices may be required depending on the meeting's specifics.

## MR04-009

The L1 skill involves enabling the projector (device 'c') for all presentations, as evidenced by its consistent inclusion in successful setups across cases with 'presentation' true. Additional devices like the video conferencing terminal ('d') are required when remote attendees are present, while large meetings (large_meeting true) often include background music ('x') or decorative lights ('y'). Training sessions (training true) may require the lectern amplification ('e'), and breakout groups (breakout_groups true) typically involve the shared whiteboard link ('f'). The final setup is confirmed via 'ready()', ensuring all device requirements align with the request's attributes.

## MR04-010

The Video conferencing terminal (device 'd') is always required for every booking, regardless of the group size, remote attendance, training status, or breakout groups. It is enabled in all cases and contributes to the process points, indicating it is a fixed requirement under the venue's setup policy. No other device is consistently tied to its activation, and it is enabled before any other devices in the sequence, ensuring it is part of the final on-list for readiness.

## MR04-011

The L1 skill for enabling device 'e' (Lectern amplification) is required when the booking involves a training session or when a presentation is planned. This is evidenced by multiple cases where 'e' was enabled successfully in scenarios with training (regardless of presentation) and in cases with a presentation (even without training). The device is consistently added in these contexts, aligning with the need for amplification during structured sessions or when visual content is shared. However, 'e' is not always required, as some cases with training or presentation failed to include it, indicating that additional factors (e.g., breakout groups, remote attendees) may influence its necessity. The skill emphasizes that 'e' is conditionally required based on the presence of a training session or a planned presentation, with no direct dependency on group size or remote attendance.

## MR04-012

The L1 skill for this bucket is to enable the Shared whiteboard link (device 'f') when either a training session is planned or breakout groups are required. This device is consistently enabled across all scenarios involving training or breakout groups, indicating a direct association between these attributes and the necessity of the shared whiteboard link. Other devices like the Video conferencing terminal (d) and Lectern amplification (e) show less consistent patterns, suggesting they may depend on additional context not fully captured in the provided data. The lighting (a) and door occupancy sign (b) are frequently enabled as baseline devices, but their necessity is not explicitly tied to the attributes in the task policy.
