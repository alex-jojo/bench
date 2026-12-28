# L1 Skill Library

## MR07-001

The required devices are determined by attribute intersections. Training (training=true) necessitates projector (c) and shared whiteboard link (f). Breakout groups (breakout_groups=true) require projector (c). Large meetings (large_meeting=true) add video conferencing terminal (d) and lectern amplification (e). Remote attendees (remote_attendees=true) mandate video conferencing terminal (d). Presentations (presentation=true) require projector (c). Main lighting (a) and background music (x) are always enabled. Decorative lights (y) are optional. The final on-list must include exactly the required devices, as confirmed by the task_success metric. Contradictions in examples suggest policy ambiguities, but the skill's stated rules take precedence.

## MR07-002

The required devices are determined by the booking attributes: projector (c) is needed for presentations, whiteboard (f) for training sessions, and main lighting (a) is always required. Video conferencing (d) is required for large_meeting or remote_attendees. Breakout_groups (true) do not independently require d, as d is already covered by large_meeting or remote_attendees. Enabling d is valid only when large_meeting or remote_attendees is true. Whiteboard (f) is required only for training. Other devices (b, e, y) are invalid unless explicitly required. The on-list must include exactly the required devices, with rewards indicating valid steps (non-zero) and feedback clarifying necessary choices. Enabling d is valid when large_meeting or remote_attendees is true, but enabling unrequired devices (e.g., f when training is false) is invalid. The final on-list must match the required devices exactly, with no extras or omissions.

## MR07-003

When breakout_groups is true, enable device 'e' (Lectern amplification) as it is required for small group settings. Device 'f' (Shared whiteboard link) is required only if a presentation is planned. In cases where breakout_groups is true and no presentation is planned, 'e' is necessary, while 'f' is optional. The example shows that enabling 'e' aligns with breakout group requirements, but including 'f' without a presentation caused task failure, indicating 'f' is not required in this context. Use 'e' for breakout groups and 'f' only if a presentation is planned.

## MR07-004

Enable device 'f' (Shared whiteboard link) when the booking is a training session (training is true) or when a presentation is planned (presentation is true), as these scenarios require a shared whiteboard link for collaboration and remote participation. This is supported by case outcomes where 'f' was consistently enabled in training sessions (R10, R12) and when presentations were planned (R12, R16), despite varying remote_attendees and large_meeting conditions. The device was added in all three cases, indicating its necessity for collaborative tools in training and presentation contexts, even when other attributes like breakout_groups or remote_attendees were not explicitly required.

## MR07-005

The required devices are determined by the attributes: 'a' (Main lighting) and 'b' (Door occupancy sign) are always required. 'd' (Video conferencing terminal) is needed when remote_attendees is true. 'f' (Shared whiteboard link) is required for training sessions. 'e' (Lectern amplification) and 'x' (Background music) are required for breakout_groups. 'y' (Decorative lights) is needed when the group is small (large_meeting is false). These decisions are based on historical case outcomes where 'd' was enabled for remote attendees, 'f' for training, 'e' and 'x' for breakout groups, and 'y' for small groups.

## MR07-006

The required devices are determined by the booking attributes. For training sessions with remote attendees, the video conferencing terminal (d) is required. Breakout groups necessitate the shared whiteboard link (f). Background music (y) is enabled in scenarios with remote attendance or breakout groups. Projector (c) and lectern amplification (e) are required for presentations. Large meetings may require additional devices like main lighting (a) or door occupancy sign (b), but these are not universally mandated. The device catalog's names do not strictly dictate requirements, and 'y' is added based on observed patterns in multiple cases, though not always required. However, 'y' is only required when there is a presentation or training session, not solely based on remote attendance or breakout groups. This aligns with the policy that 'y' is not universally mandated and depends on specific conditions like presentations or training sessions. The reward is 1 only when 'y' is explicitly required by the booking attributes, otherwise 0. The errors indicate that the skill's rule incorrectly assumed 'y' was always required in remote or breakout scenarios, but the policy allows exceptions when other factors (like presentations) override this. The correct rule is: 'y' is required only when there is a presentation or training session, not solely based on remote attendance or breakout groups.

## MR07-007

The task requires enabling device 'a' (Main lighting) in all cases, as it was consistently enabled in successful outcomes and rewarded in every step. Other devices depend on specific attributes: 'd' (Video conferencing terminal) is required when remote attendees are present, 'e' (Lectern amplification) is needed for presentations, and 'f' (Shared whiteboard link) is used in training sessions. However, 'a' is always required regardless of other factors, as evidenced by its consistent inclusion in successful device lists and immediate reward for enabling it.

## MR07-008

The Door occupancy sign (device b) is always required in successful bookings, as it is enabled in all cases where the task is completed. Other devices are required based on the attributes: projector (c) for presentations, video conferencing terminal (d) for remote attendees, shared whiteboard link (f) for training sessions, and additional devices for large meetings or breakout groups. Device b is a fixed requirement regardless of the specific attributes, as it is consistently enabled in all successful scenarios.

## MR07-009

The required devices are determined by the booking attributes. Projector (c) is required only when a presentation is planned. Video conferencing (d) is needed when remote attendees are present. Whiteboard link (f) is required for training sessions or breakout groups. Main lighting (a) and door sign (b) are necessary for large meetings. Lectern amplification (e) is required for presentations. These rules align with the evidence, including counterexamples where enabling projector (c) when presentation is false resulted in a reward of 0, confirming it is unnecessary. The conditions are validated by the recorded rewards and states, with no exceptions invented beyond the explicit rules.

## MR07-010

The required devices are Main lighting (a), Door occupancy sign (b), Video conferencing terminal (d), and Lectern amplification (e) in all cases. When a presentation is planned, the Projector (c) is also required. Additionally, if the booking involves a training session and a presentation, the Shared whiteboard link (f) is necessary. For breakout groups, the Shared whiteboard link (f) is also required.

## MR07-011

The device 'e' (Lectern amplification) is required if and only if a presentation is planned. This is confirmed by 10 consistent cases where 'e' was enabled in requests with a presentation and disabled in requests without one. Contradictions (8 cases) occur when 'e' is enabled without a presentation, leading to failed outcomes. The skill's condition is validated by the reward structure: enabling 'e' in presentation-true scenarios (reward 1) and in presentation-false scenarios (reward 0). Cross-feedback uncertainty arises in breakout-group cases without presentations, but the skill's rule remains unchallenged by evidence. No other attributes (training, large_meeting, remote_attendees, breakout_groups) independently determine 'e's requirement; it is solely tied to the 'presentation' flag.

## MR07-012

The Shared whiteboard link (f) is required when training is true, breakout_groups is true, or remote_attendees is true. However, it is not required when training and remote_attendees are both true but breakout_groups is false. Additionally, f is not required when all three attributes (training, breakout_groups, remote_attendees) are false. This aligns with the counterexamples where f was incorrectly enabled in scenarios violating these conditions, resulting in zero rewards. The policy excludes f in cases where training and remote_attendees are true without breakout_groups, and when all three attributes are false.
