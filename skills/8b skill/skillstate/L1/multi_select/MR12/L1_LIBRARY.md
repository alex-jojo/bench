# L1 Skill Library

## MR12-001

The L1 skill involves enabling the projector (device 'c') for all training sessions, regardless of other attributes, and the video conferencing terminal (device 'd') when remote attendees are present. Main lighting ('a') and door occupancy sign ('b') are always required. The shared whiteboard link ('f') is enabled in cases with breakout groups, while decorative lights ('x') are optional. Devices like lectern amplification ('e') may be added based on specific training session needs, but their inclusion is inconsistent across cases, indicating potential variability in setup policies.

## MR12-002

The Video conferencing terminal (d) is not required for in-person meetings without remote attendees, as evidenced by cases R08 and R09 where it was enabled but the task failed. Instead, devices like the projector (c) and lectern amplification (e) are required for training sessions and presentations, respectively. The shared whiteboard link (f) is enabled when breakout groups are planned, as seen in R10. All devices start disabled, and the correct setup depends on the combination of training, presentation, and breakout group attributes, with 'd' only needed when remote attendees are present.

## MR12-003

For training sessions with a presentation and breakout groups, the required devices are main lighting (a), door occupancy sign (b), projector (c), lectern amplification (e), and shared whiteboard link (f). Video conferencing terminal (d) is required if remote attendees are present. Main lighting and door occupancy sign are always enabled. Breakout groups necessitate the shared whiteboard link, while presentations require the projector and lectern. Training sessions mandate the projector and lectern, with additional devices based on remote attendance or breakout group needs.

## MR12-004

The L1 skill for device selection involves enabling the shared whiteboard link (device 'f') when breakout groups are present or remote attendees are expected. Additionally, the projector ('c') is required for presentations, the video conferencing terminal ('d') for remote participation, and the lectern amplification ('e') for training sessions. Fixed lighting ('a') and door sign ('b') are always enabled, while decorative lights ('y') are used for large meetings. The setup prioritizes devices based on attributes like training, presentation, and group size, with 'f' consistently added across cases involving remote attendance or breakout groups, though final success depends on accurate alignment with all required attributes.

## MR12-005

Enabling device 'x' (Background music) is required when the meeting is described as large (large_meeting = true), regardless of other attributes. This pattern is observed in both cases where large_meeting was true, even when other conditions like breakout_groups or training varied. The device is consistently added in such scenarios, aligning with the fixed setup policy for large gatherings.

## MR12-006

Enable device 'y' (Decorative lights) when a presentation is planned, as observed in both cases where 'presentation' was true (R05 and R17). This pattern holds despite variations in group size, remote attendance, and breakout groups, indicating 'y' is conditionally required for presentations regardless of other attributes. However, task success was not achieved in either case, suggesting additional device requirements or policy nuances not captured by this pattern.

## MR12-007

Device 'a' (Main lighting) is always required and must be enabled first in every booking. This is evidenced by its consistent reward of 1 across all 19 cases, indicating it is a mandatory device in the fixed setup policy. It is enabled regardless of group size, remote attendance, training status, presentation plans, or breakout groups, as it was activated in all scenarios (19/19 cases). The device is permanently added to the on-list upon first enablement, and its inclusion is critical for room readiness, as failures in final setups often included or excluded it alongside other devices.

## MR12-008

The L1 skill for this bucket is to enable the 'Door occupancy sign' (device 'b') as a required device in all cases, as it consistently receives a reward (reward:1) across all scenarios. Additionally, other devices are conditionally enabled based on specific attributes: 'Main lighting' (a) is always on, 'Projector' (c) is required when a presentation is planned, 'Video conferencing terminal' (d) is needed for remote attendees, and 'Shared whiteboard link' (f) is required for breakout groups. 'Background music' (y) and 'Decorative lights' (x) are occasionally enabled but are not universally required. The final 'ready()' action must confirm the on-list contains exactly the required devices, with 'b' always present and other devices activated based on the attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).

## MR12-009

The projector (device 'c') is required when a presentation is planned, regardless of breakout groups or remote attendance, and is consistently enabled in training sessions with presentations. It is always required when 'presentation' is true, and often accompanies other devices like the video conferencing terminal ('d') for remote attendees. However, its activation is not directly tied to group size or breakout groups, as evidenced by cases where 'large_meeting' was true but 'breakout_groups' was false, and vice versa, both requiring 'c' when a presentation was planned.

## MR12-010

The L1 skill for this bucket involves enabling the Video conferencing terminal (d) when remote_attendees is true, as it consistently receives a reward across multiple cases. The Projector (c) is required for presentations, Lectern amplification (e) for training sessions, Shared whiteboard link (f) for breakout groups, and Main lighting (a) and Door occupancy sign (b) for large groups. These devices are enabled based on the attributes: remote_attendees triggers d, presentation triggers c, training triggers e, breakout_groups triggers f, and large_meeting triggers a and b. Each device is activated according to at most two attributes, aligning with the policy's constraints.

## MR12-011

The L1 skill involves enabling device 'e' (Lectern amplification) when the booking includes a training session and a large group, regardless of remote attendance or presentation plans. Across six cases, 'e' was consistently rewarded (reward=1) during enable_device calls, indicating its necessity in scenarios with training and large_meeting attributes. While remote_attendees and presentation status varied, 'e' was always part of the successful final on-list when the room was ready. This suggests 'e' is required for training sessions with large groups, aligning with the policy's focus on functional dependencies over direct attribute matches. The device's inclusion in all successful outcomes (5/6 cases) confirms its critical role in these conditions.

## MR12-012

The L1 skill involves enabling the Shared whiteboard link (device 'f') for all training sessions, as evidenced by its consistent reward (reward:1) across cases where training is true. This device is required regardless of group size, remote attendance, or breakout groups. When remote attendees are present, the Video conferencing terminal ('d') is also enabled, but 'f' remains universally necessary for training. Other devices like 'a' (Main lighting) and 'b' (Door occupancy sign) are conditionally enabled based on group size and setup, but 'f' is the sole device directly tied to the training attribute across all cases.
