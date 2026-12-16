# L1 Skill Library

## MR12-001

The L1 skill involves enabling the projector (device 'c') for all training sessions, regardless of other attributes, and the video conferencing terminal (device 'd') when remote attendees are present. Main lighting ('a') and door occupancy sign ('b') are always required. The shared whiteboard link ('f') is enabled in cases with breakout groups, while decorative lights ('x') are optional. Devices like lectern amplification ('e') may be added based on specific training session needs, but their inclusion is inconsistent across cases, indicating potential variability in setup policies.

## MR12-002

The Video conferencing terminal (d) is not required for in-person meetings without remote attendees, as evidenced by cases R08 and R09 where it was enabled but the task failed. Instead, devices like the projector (c) and lectern amplification (e) are required for training sessions and presentations, respectively. The shared whiteboard link (f) is enabled when breakout groups are planned, as seen in R10. All devices start disabled, and the correct setup depends on the combination of training, presentation, and breakout group attributes, with 'd' only needed when remote attendees are present.

## MR12-003

For training sessions, projector (c) and shared whiteboard link (f) are required. Video conferencing terminal (d) is needed for remote attendees. Breakout groups necessitate shared whiteboard link (f). Lectern (e) is not required for presentations or training, but enabling it may yield rewards in unspecified contexts. Main lighting (a) and door occupancy sign (b) are not required unless explicitly stated. Rewards depend on alignment with these conditions, with 0 for unnecessary devices like lectern (e) in non-presentation contexts. Evidence contradicts claims that main lighting (a) and door occupancy sign (b) are always enabled, as counterexamples show valid configurations with these devices off. The rule for lectern (e) remains uncertain due to conflicting rewards in non-presentation scenarios. Training requires c and f, while remote attendees need d. Breakout groups require f. Lectern (e) is not tied to any specific condition, but its usage is not restricted to presentations or training alone. The evidence shows that enabling e can be rewarded even without a presentation or training session, making its requirements unclear beyond the stated conditions.

## MR12-004

The L1 skill for device selection involves enabling the shared whiteboard link (device 'f') only when breakout groups are explicitly present, not solely based on remote attendees. The projector ('c') is required for presentations, the video conferencing terminal ('d') for remote participation, and the lectern amplification ('e') for training sessions. Fixed lighting ('a') and the door sign ('b') are always enabled. Decorative lights ('y') are used for large meetings. The setup prioritizes devices based on attributes like training, presentation, and group size, with 'f' consistently added across cases involving breakout groups, though final success depends on accurate alignment with all required attributes. However, the evidence shows contradictions in reward outcomes for 'f' when remote attendees are present without breakout groups, indicating uncertainty in the exact conditions for 'f'.

## MR12-005

Enabling device 'x' (Background music) is required when the meeting is described as large (large_meeting = true), regardless of other attributes. This pattern is observed in both cases where large_meeting was true, even when other conditions like breakout_groups or training varied. The device is consistently added in such scenarios, aligning with the fixed setup policy for large gatherings.

## MR12-006

Enabling device 'y' (Decorative lights) when a presentation is planned does not guarantee a reward, as evidenced by R05 and R17 where predictions of 1 were contradicted by expected rewards of 0. The pattern suggests additional conditional factors (e.g., group size, remote attendance, or training status) may override the presentation attribute, indicating the rule is insufficiently defined. The immediate reward remains uncertain without further evidence, but the historical data contradicts the initial assumption of a direct correlation between presentation and 'y' activation.

## MR12-007

Device 'a' (Main lighting) is always required and must be enabled first in every booking. This is evidenced by its consistent reward of 1 across all 19 cases, indicating it is a mandatory device in the fixed setup policy. It is enabled regardless of group size, remote attendance, training status, presentation plans, or breakout groups, as it was activated in all scenarios (19/19 cases). The device is permanently added to the on-list upon first enablement, and its inclusion is critical for room readiness, as failures in final setups often included or excluded it alongside other devices.

## MR12-008

The L1 skill for this bucket is to enable the 'Door occupancy sign' (device 'b') as a required device in all cases, as it consistently receives a reward (reward:1) across all scenarios. Additionally, other devices are conditionally enabled based on specific attributes: 'Main lighting' (a) is always on, 'Projector' (c) is required when a presentation is planned, 'Video conferencing terminal' (d) is needed for remote attendees, and 'Shared whiteboard link' (f) is required for breakout groups. 'Background music' (y) and 'Decorative lights' (x) are occasionally enabled but are not universally required. The final 'ready()' action must confirm the on-list contains exactly the required devices, with 'b' always present and other devices activated based on the attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).

## MR12-009

The projector (device 'c') is required when 'presentation' is true, with a consistent reward of 1 in all such cases. This applies regardless of breakout groups, remote attendance, or group size. Counterexamples where 'presentation' was false and 'c' was enabled received a reward of 0, confirming the rule's validity when 'presentation' is true. The reward is directly tied to the 'presentation' attribute, with no dependency on other factors like training sessions or remote participation.

## MR12-010

The L1 skill for this bucket involves enabling the Video conferencing terminal (d) when remote_attendees is true, as it consistently receives a reward across multiple cases. The Projector (c) is required for presentations, Lectern amplification (e) for training sessions, Shared whiteboard link (f) for breakout groups, and Main lighting (a) and Door occupancy sign (b) for large groups. These devices are enabled based on the attributes: remote_attendees triggers d, presentation triggers c, training triggers e, breakout_groups triggers f, and large_meeting triggers a and b. Each device is activated according to at most two attributes, aligning with the policy's constraints. Rewards are 1 when conditions are met and 0 otherwise, validated by counterexamples where incorrect device enables result in 0 reward, confirming the rules' validity.

## MR12-011

The L1 skill involves enabling device 'e' (Lectern amplification) when the booking includes a training session, a large group, and no breakout groups. This is supported by five cases where these conditions were met and 'e' was consistently rewarded (reward=1), while one counterexample showed 'e' was not rewarded when breakout groups were present despite training and large_meeting. The reward depends on the absence of breakout groups, indicating 'e' is required for training sessions with large groups only when attendees remain together. The original claim's omission of breakout_groups as a conditional factor led to the contradiction, necessitating its inclusion as a critical condition. The reward remains 1 for valid cases and 0 for invalid ones, aligning with the policy's focus on functional dependencies over direct attribute matches. The device's inclusion in all successful outcomes (4/5 cases) confirms its critical role in these conditions, while the counterexample highlights the necessity of breakout_groups as a disqualifying factor. The revised rule accounts for this by explicitly requiring the absence of breakout groups to trigger 'e' activation.

## MR12-012

The L1 skill involves enabling the Shared whiteboard link (device 'f') for all training sessions, as evidenced by its consistent reward (reward:1) across cases where training is true. This device is required regardless of group size, remote attendance, or breakout groups. When remote attendees are present, the Video conferencing terminal ('d') is also enabled, but 'f' remains universally necessary for training. Other devices like 'a' (Main lighting) and 'b' (Door occupancy sign) are conditionally enabled based on group size and setup, but 'f' is the sole device directly tied to the training attribute across all cases.
