# L1 Skill Library

## MR09-001

The required devices depend on training, breakout groups, and remote attendees. Projector (c) is required only for training (training=true). Video conferencing terminal (d) is required for remote attendees (remote_attendees=true). Shared whiteboard link (f) is required for breakout groups (breakout_groups=true). Large meetings (large_meeting=true) add background music (x) and decorative lights (y). However, the initial skill incorrectly assumed breakout groups required both c and f, and large meetings always added x/y, leading to contradictions in feedback. Correct conditions: c only for training, d for remote attendees, f for breakout groups, x/y for large_meeting. The final on-list must include exactly these devices as confirmed by task_success.

## MR09-002

The required devices are determined by the attributes: presentation (projector 'c' and shared whiteboard 'f'), large_meeting (main lighting 'a' and door occupancy sign 'b'), and breakout_groups (video conferencing terminal 'd') only if true. Remote_attendees also require 'd'. Training (not applicable here) might require 'e', but no evidence supports its inclusion. 'd' is required only when breakout_groups or remote_attendees are true; otherwise, it is not needed. 'e' is not required without explicit evidence. 'y' is not required unless specified. The skill's previous claim that 'd' is required in cases without breakout_groups or remote_attendees is invalid, as shown by counterexamples where 'd' was enabled without these conditions, contradicting the policy.

## MR09-003

The required device 'e' (Lectern amplification) is always enabled when breakout groups are true, as evidenced by its inclusion in all three cases. Other devices depend on the attributes: 'c' (Projector) is required for presentations, 'd' (Video conferencing terminal) is needed for remote attendees, and 'y' (Background music) is used in breakout groups. Training sessions require 'c' and 'd' if presentations are planned, while large meetings may necessitate 'a' (Main lighting) and 'b' (Door occupancy sign). The device 'e' is consistently enabled in all cases where breakout groups are true, aligning with the policy's requirement to enable it in such scenarios.

## MR09-004

The required device 'f' (Shared whiteboard link) is not universally required but depends on specific conditions. 'a' (Main lighting) and 'b' (Door occupancy sign) are always required, though historical records show contradictions. 'c' (Projector) is needed for presentations or large meetings, 'd' (Video conferencing terminal) for remote attendees or large meetings, 'e' (Lectern amplification) for training sessions, and 'x' (Background music) for breakout groups. 'a' and 'b' are consistently required, but 'f' is conditionally enabled based on attributes, not always. The skill acknowledges contradictions in historical data, leaving some conditions uncertain.

## MR09-005

The required devices are determined by the following conditions: Main lighting (a) and door occupancy sign (b) are always required for large meetings. Video conferencing terminal (d) is needed for remote attendees. Projector (c) and lectern amplification (e) are required for training sessions or presentations. Shared whiteboard link (f) and background music (x) are mandatory for large meetings. These selections align with the venue's fixed setup policy, ensuring all necessary equipment is enabled based on the specified attributes, with no device left off in a successful booking.

## MR09-006

The required devices for the booking are determined by the venue's fixed setup policy, which consistently includes devices 'a' (Main lighting), 'b' (Door occupancy sign), 'c' (Projector), 'd' (Video conferencing terminal), 'e' (Lectern amplification), and 'y' (Decorative lights) across all cases. These devices are enabled regardless of specific attributes like presentation, remote attendees, or breakout groups, as evidenced by the final ready states in all three cases (R05, R11, R15), where 'y' is added in every step and remains in the on-list. The policy prioritizes a standardized setup, ensuring these devices are always enabled to meet the venue's predefined requirements, even when attributes suggest alternative configurations.

## MR09-007

The required devices for a booking are determined by the attributes of the request. Main lighting (a) is always required. Video conferencing terminal (d) is enabled when remote_attendees or training is true. Projector (c) is enabled for presentation or training. Shared whiteboard link (f) is enabled for presentation, training, or breakout_groups. Lectern amplification (e) is enabled for presentation. Background music (x) is enabled for large_meeting. Decorative lights (y) are enabled for presentation. Each device is enabled based on the specific combination of attributes, with no device required beyond these conditions.

## MR09-008

The required devices for a booking are determined by the attributes: presentation (projector 'c' and lectern amplification 'e' when true), remote_attendees (video conferencing terminal 'd' when true), training (additional devices like 'f' or 'x' for collaboration), large_meeting (more devices like 'a' for lighting), and breakout_groups (devices like 'f' for whiteboards). Device 'b' (door occupancy sign) is frequently enabled across cases but is not directly tied to any specific attribute, suggesting it may be a baseline requirement. Devices are enabled based on the observed patterns in historical outcomes, with 'b' consistently appearing in successful cases, though its necessity is not explicitly defined by the attributes.

## MR09-009

The required devices are determined by the presence of a presentation (projector 'c' and video conferencing terminal 'd'), training (lectern amplification 'e'), breakout groups (shared whiteboard link 'f'), and always required devices 'a' (main lighting) and 'b' (door occupancy sign). Projector 'c' and video conferencing terminal 'd' are enabled when a presentation is planned. Lectern amplification 'e' is required for training sessions. Shared whiteboard link 'f' is needed for breakout groups. Main lighting 'a' and door occupancy sign 'b' are always enabled. These selections align with the observed patterns in successful cases, where 'c' and 'd' are enabled for presentations, 'e' for training, 'f' for breakout groups, and 'a' and 'b' are consistently on.

## MR09-010

The video conferencing terminal (d) is required when training is true, remote_attendees is true, or large_meeting is true and (training or remote_attendees) is also true. It is enabled in successful cases where these conditions are met. Additional devices like the projector (c) and lectern amplification (e) are enabled when training is true and presentation is planned. Breakout groups (breakout_groups true) do not require additional devices beyond the terminal. However, the policy is contradicted in cases where large_meeting is true without training or remote_attendees, as enabling the terminal in such scenarios yielded zero reward, suggesting the terminal is not universally required for large groups alone. The terminal is consistently enabled in training sessions with remote attendees or large groups, but its necessity in other contexts remains uncertain due to conflicting evidence.

## MR09-011

The required devices for a training session with remote attendees and a presentation are main lighting (a), door occupancy sign (b), projector (c), video conferencing terminal (d), and lectern amplification (e). These devices are enabled when training is true, remote_attendees is true, and presentation is true. However, the policy is inconsistent in cases where these attributes are not met, as evidenced by a counterexample where training is false but device e was enabled with 0 reward. The skill applies only when the three attributes (training, remote_attendees, presentation) are true, but other factors like large_meeting or breakout_groups may introduce uncertainty. The catalog confirms these five devices are necessary for the task, but the policy lacks explicit rules for edge cases involving group size or breakout sessions.

## MR09-012

The shared whiteboard link (f) is always required, as evidenced by its consistent enablement in all cases. Additional devices depend on the attributes: projector (c) is required for training sessions, video conferencing terminal (d) for remote attendees or breakout groups, and lectern amplification (e) for presentations. Breakout groups necessitate the whiteboard link (f), while large meetings require additional lighting (a) or background music (x). Device 'f' is universally enabled, and other devices are added based on the presence of training, remote attendance, or breakout groups, as seen in cases R13 and R14 where 'f' was enabled alongside other devices for training and breakout scenarios.
