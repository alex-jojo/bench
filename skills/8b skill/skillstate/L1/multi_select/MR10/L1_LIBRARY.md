# L1 Skill Library

## MR10-001

The L1 skill involves enabling the projector (device 'c') when a training session or presentation is required, as both cases (R03 and R19) included this action. However, task success depends on additional devices based on attributes like remote attendance and breakout groups. In R03 (small group, remote attendees, training, presentation, breakout groups), the projector was enabled alongside the video conferencing terminal ('d') and whiteboard link ('f'), while in R19 (large group, in-person, no training, no presentation, breakout groups), the projector was added to the door sign ('b') and whiteboard link ('f'). Despite these steps, both cases failed to achieve task success, indicating that the required device set depends on combinations of attributes (e.g., training, remote_attendees, breakout_groups) and that missing or incorrect devices (e.g., 'd' in R19) lead to failure. The skill generalizes that enabling 'c' is part of the process but not sufficient on its own, requiring contextual adjustments based on the meeting's attributes.

## MR10-002

The L1 skill involves enabling the Video Conferencing Terminal (device 'd') as a foundational step, but final device selection depends on specific attributes. In cases with a presentation and breakout groups (e.g., R14), additional devices like Lectern Amplification ('e') and Decorative Lights ('y') are enabled, while large groups may require Background Music ('x'). Conversely, small groups without presentations (e.g., R05) rely on basic setup with lighting ('a') and door signs ('b'). The process emphasizes incremental device activation, with the final ready() call confirming the complete set based on contextual factors like group size and presentation needs.

## MR10-003

The L1 skill identifies required devices based on the booking attributes. Main lighting (a) and door occupancy sign (b) are always enabled. The projector (c) and lectern amplification (e) are required for presentations. The video conferencing terminal (d) is needed when there are remote attendees or breakout groups. Background music (x) and decorative lights (y) are optional, appearing in some cases but not others. These patterns align with the observed device enablements across the three cases, with 'a' and 'b' consistently on, 'c' and 'e' tied to presentations, and 'd' linked to remote attendance or breakout groups.

## MR10-004

The L1 skill for this bucket involves selecting devices based on the combination of attributes: training sessions require the shared whiteboard link (f) and projector (c), while remote attendees necessitate the video conferencing terminal (d). Breakout groups may also require the shared whiteboard (f). However, the presence of these attributes does not guarantee device necessity, as evidenced by case R16 (training, remote attendees, presentation) where enabling 'f' yielded a reward of 0, indicating it was not required. The final on-list for R16 included 'f' but failed, suggesting additional devices like the projector (c) and video conferencing terminal (d) were missing. In contrast, case R19 (regular meeting, breakout groups) enabled 'f' but failed, highlighting that breakout groups alone may not suffice without other devices. The skill emphasizes that device requirements depend on attribute interactions, and some devices may be conditionally required based on overlapping attributes, with no single attribute dictating necessity.

## MR10-005

The L1 skill for device selection involves enabling devices based on specific attributes: main lighting (a) is always required. Video conferencing terminal (d) and door occupancy sign (b) are enabled when remote_attendees is true. Projector (c) and lectern amplification (e) are required for presentations. Shared whiteboard link (f) is needed for breakout_groups. Background music (x) is occasionally added but not consistently tied to attributes. Training sessions may influence device selection, but no direct correlation was observed. Devices are enabled sequentially, with the final ready() call confirming the complete set when all conditions are met.

## MR10-006

The L1 skill involves enabling the decorative lights (device 'y') in all scenarios as a baseline, with additional devices selected based on specific attributes: projector ('c') and video conferencing terminal ('d') for remote attendees or training sessions; lectern amplification ('e') and background music ('x') for large groups with presentations; and shared whiteboard link ('f') for breakout groups. Devices are enabled according to at most two attributes, with 'y' always required regardless of other factors.

## MR10-007

The L1 skill for this bucket involves enabling the Main lighting (device 'a') as a mandatory device for all bookings. Additional devices are conditionally required based on specific attributes: the Video conferencing terminal (d) is enabled when remote attendees are present, the Projector (c) and Lectern amplification (e) are required for presentations, and the Door occupancy sign (b) is needed for large groups. Training sessions may also require the Shared whiteboard link (f) when breakout groups are involved. These patterns are derived from observed successful outcomes across varying meeting configurations, ensuring devices align with the room's setup policy based on the specified attributes.

## MR10-008

The Door occupancy sign (device 'b') is required when there are remote attendees (remote_attendees = true) or when the group is large (large_meeting = true). This is evidenced by 12 out of 19 cases where 'b' was enabled alongside other devices in scenarios with remote attendees or large groups, leading to successful outcomes. Conversely, cases without remote attendees or small groups (e.g., R05) showed failures when 'b' was enabled, indicating it is not required in those contexts. The device is consistently enabled in scenarios requiring it, aligning with the fixed setup policy based on these two attributes.

## MR10-009

Enable the projector (device 'c') whenever a presentation is planned, as it was consistently rewarded in all cases with a presentation, regardless of other attributes like group size or remote attendance. In training sessions, the projector is required, but additional devices like the video conferencing terminal ('d') or background music ('x') may be needed based on specific conditions such as remote attendees or breakout groups.

## MR10-010

The Video conferencing terminal (device 'd') is required when remote attendees are present. It is also enabled in training sessions, particularly when breakout groups are involved, even without remote attendees. The primary condition for enabling 'd' is the presence of remote participants, with training sessions and breakout groups acting as secondary factors. Across all cases, 'd' was consistently enabled when remote_attendees was true, and in some instances where training was true and breakout groups were split, 'd' was enabled regardless of remote_attendees status. This suggests that 'd' is primarily driven by remote attendance, with training and breakout groups adding additional context for its necessity.

## MR10-011

For training sessions, the Lectern amplification (e) is always required. Additional devices are enabled based on specific attributes: if a presentation is planned, the Projector (c) is needed; if remote attendees are present, the Video conferencing terminal (d) is required; and for large groups, Main lighting (a) and Door occupancy sign (b) are activated. Breakout groups (f) and Decorative lights (y) are not used in this context. The fixed setup ensures devices are enabled according to these conditions, with 'e' as a mandatory component for all training bookings.

## MR10-012

The required devices for a booking are Main lighting (a), Video conferencing terminal (d), and Shared whiteboard link (f) in all cases. The Door occupancy sign (b) is enabled when the group is small and there's a presentation, while the Projector (c) and Background music (x) are only required in specific scenarios involving a presentation. This is based on the observed patterns across the four cases, where remote_attendees and breakout_groups are consistently true, leading to the inclusion of d and f, and a is always on.
