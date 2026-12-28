# L1 Skill Library

## MR11-001

The projector (c) is always required for bookings, as evidenced by its inclusion in both cases (R11 and R19). In R11 (small group, breakout groups), additional devices like the shared whiteboard link (f) and background music (x) are enabled. In R19 (large group, training session), devices like the video conferencing terminal (d), lectern amplification (e), and decorative lights (y) are added. The fixed policy ensures the projector is always on, while other devices depend on attributes like training, large_meeting, and breakout_groups. The on-list must include 'c' and other devices based on the specific booking attributes, with no device left off in a failed episode.

## MR11-002

The main lighting (a) is always required. For training sessions, the projector (c) and shared whiteboard (f) are needed. The video conferencing terminal (d) is enabled in both cases but may not be required. The shared whiteboard (f) is required for breakout groups and presentations. The final on-list must include a, c, and f, with additional devices based on specific attributes like presentation or remote attendees. The video conferencing terminal (d) is not consistently required and may be enabled in cases where it is not necessary, leading to task_success failures if not properly validated.

## MR11-003

Device 'e' (Lectern amplification) is required when the meeting is a training session or when breakout groups are planned. This is evidenced by cases where 'e' was enabled in training sessions (R08, R20) and in scenarios with breakout groups (R08, R13), despite varying other attributes like presentation or remote attendees. The policy indicates that device names do not strictly correlate with necessity, so the required status of 'e' is determined by these two conditions.

## MR11-004

The Shared whiteboard link (device 'f') is required for all training sessions, as evidenced by its consistent enablement in cases where 'training' is true. In R15 and R17 (training with presentation), 'f' was added alongside other devices, while in R20 (training without presentation), 'f' was enabled alone. This suggests 'f' is a mandatory device for training, regardless of presentation status. Other devices are context-dependent, but 'f' is always required when 'training' is true.

## MR11-005

The required devices are determined by the meeting attributes: training (true) requires projector (c) and amplification (e); remote_attendees (true) requires video conferencing terminal (d); breakout_groups (true) requires whiteboard link (f); large_meeting (true) requires main lighting (a); and presentation (true) requires background music (x). Devices are enabled based on these conditions, with no automatic inclusion of devices not explicitly tied to the attributes. The policy prioritizes training and breakout_group requirements, while background music is only enabled if a presentation is planned. All devices start off, and the final on-list must match exactly the required devices for success.

## MR11-006

The required devices depend on the attributes: background music (y) is always enabled. Projector (c) is required for presentations or large meetings. Video conferencing terminal (d) is needed for remote attendees or breakout groups. Lectern amplification (e) and whiteboard link (f) are required for training sessions. Main lighting (a) and door sign (b) are always on. These decisions align with the observed cases where 'y' was enabled in all scenarios, and other devices were added based on the specific attributes of each booking.

## MR11-007

The device 'a' (Main lighting) is always required for the booking. It is consistently enabled first in all cases, as evidenced by the reward given for its initial enablement and its presence in the on-list across all successful outcomes. Other devices are added based on specific attributes like training, large meeting, or breakout groups, but 'a' is a fundamental requirement that must be enabled first.

## MR11-008

The device 'b' (Door occupancy sign) is required in all scenarios involving training sessions, large groups, remote attendees, or breakout groups. It is consistently enabled in cases where a presentation is planned, regardless of group size or remote participation. The device is always added in steps where the request includes training, large meetings, or remote attendees, aligning with the policy that 'b' is necessary for these conditions. It is never required in non-training meetings without breakout groups or presentations.

## MR11-009

The required devices for the booking are determined by the presence of a presentation (which necessitates the projector 'c' and lectern amplification 'e'), remote attendees (requiring the video conferencing terminal 'd'), a large meeting (calling for the door occupancy sign 'b'), and breakout groups (needing the shared whiteboard link 'f'). These devices are enabled based on the attributes of the booking request, with the projector and amplification always required for presentations, the video conferencing terminal for remote attendees, the door sign for large groups, and the whiteboard link for breakout sessions. The final on-list must include exactly these devices to confirm the room is ready.

## MR11-010

The required device for the booking is the video conferencing terminal (d). This device is consistently enabled in successful cases, particularly when there are remote attendees or a training session. Other devices like the projector (c), lectern amplification (e), and shared whiteboard link (f) are enabled based on specific attributes (presentation, breakout groups), but the video conferencing terminal is always required. The decision is grounded in the fixed setup policy and historical outcomes where 'd' was always enabled in successful scenarios, aligning with the need for remote access and training sessions.

## MR11-011

The required devices for the booking depend on the attributes: if training is true, presentation is true, remote_attendees is true, and large_meeting is true, then the required devices are a (Main lighting), b (Door occupancy sign), c (Projector), d (Video conferencing terminal), and e (Lectern amplification). These devices are enabled based on the presence of a training session, the need for a presentation, remote attendance, and a large group. The device 'e' (Lectern amplification) is consistently enabled in successful cases when a presentation is planned, while other devices like 'c' (Projector) and 'd' (Video conferencing terminal) are required for presentation and remote attendees, respectively. Main lighting (a) and door occupancy sign (b) are included when the group is large. The shared whiteboard (f) and background music (x) are not required in all cases and are omitted when not needed.

## MR11-012

Device 'f' (Shared whiteboard link) is required when breakout_groups is true, as evidenced by 4 out of 10 cases where breakout_groups was true and 'f' was enabled. This pattern holds across training and non-training sessions, with 'f' being enabled in scenarios involving breakout groups regardless of training status. However, 'f' is not required in cases where breakout_groups is false, as seen in 6 out of 10 instances where 'f' was not included in the final on-list.
