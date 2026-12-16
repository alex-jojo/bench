# L1 Skill Library

## MR04-001

The L1 skill involves enabling devices based on attribute interactions. When training is true and remote_attendees is true, the video conferencing terminal (d) is always required. For presentations with breakout_groups, both c and d are typically enabled, but additional devices like f may be needed. Enabling projector (c) sometimes yields a reward but does not guarantee success, with no clear rule linking it to specific conditions. The fixed setup policy requires systematic activation based on attribute combinations, but exact requirements remain uncertain in cases with overlapping or ambiguous conditions. Rewards for enabling c vary without consistent patterns, and task success depends on complete device sets, making some requirements indeterminate.

## MR04-002

The L1 skill involves enabling the Video conferencing terminal (device 'd') as an initial step for large in-person meetings with presentations, regardless of breakout groups. However, additional devices like the Projector ('c') and Decorative lights ('y') are required when breakout groups are present, while the Shared whiteboard link ('f') is added in non-breakout scenarios. Enabling 'd' alone does not guarantee success, as both cases with reward 0 showed varying final device sets, emphasizing that breakout_groups (true) and other attributes (presentation, large_meeting) drive additional device requirements beyond the initial 'd' enablement.

## MR04-003

For training sessions, the required devices are consistently a (Main lighting), b (Door occupancy sign), d (Video conferencing terminal), e (Lectern amplification), f (Shared whiteboard link), and y (Decorative lights), regardless of whether a presentation is planned or breakout groups are used. This pattern holds across cases where training is true, with no variation in the required device set despite differing values for presentation and breakout_groups. Enabling device e (Lectern amplification) in the first step of both cases did not yield a reward, but it was included in the final on-list, indicating it is always required for training sessions. The fixed setup policy ensures identical device requirements for training bookings, irrespective of other attributes.

## MR04-004

In the task of selecting required devices for a room booking, the L1 skill involves enabling devices based on the meeting attributes. Baseline devices 'a' (Main lighting), 'b' (Door occupancy sign), and 'd' (Video conferencing terminal) are always required. Additional devices depend on specific attributes: 'e' (Lectern amplification) is enabled for presentations, 'x' (Background music) for non-remote meetings, and 'y' (Decorative lights) when no remote attendees are present. Device 'f' (Shared whiteboard link) is required specifically when breakout groups are present, as evidenced by counterexamples where enabling 'f' yielded reward 1 in meetings with breakout groups regardless of training status. Training is not a required condition for 'f', contradicting prior claims. The exact conditions for 'f' remain partially uncertain due to conflicting evidence, though it is not universally unnecessary as previously claimed.

## MR04-005

Enabling device 'x' (Background music) does not yield a reward in scenarios without remote attendees or training sessions, as evidenced by R11. The reward remains 0 in this case, indicating it is not a required device under these conditions. The policy does not mandate 'x' for large meetings or presentations, making its inclusion optional and unrewarded here.

## MR04-006

The immediate reward is 0 when enabling decorative lights (y) without explicit conditions like remote attendees or presentations. Historical data shows reward 0 for unnecessary activation, confirming y is not universally required. The correct rule excludes y from being always enabled, aligning with observed outcomes where its activation was invalid.

## MR04-007

The L1 skill ensures Main lighting (a) is enabled first, triggering a reward of 1 for its initial activation. Subsequent device enables depend on attributes, but the first action's reward is guaranteed by the mandatory 'a' enable. Historical examples confirm this pattern, aligning with the policy that 'a' is always required first. The reward is 1 when 'a' is enabled initially, as it is the sole device with a fixed requirement. Other devices are conditional, but 'a' is universally required, making its activation the sole guaranteed reward.

## MR04-008

The Door occupancy sign (device 'b') is required when remote_attendees is true or breakout_groups is true. It is also enabled in training sessions regardless of other attributes. The device is consistently part of successful setups in scenarios involving remote participation or group splitting, but its necessity is not solely tied to these factors. Observations show that enabling 'b' is a critical step in most successful configurations, though additional devices may be required depending on the meeting's specifics.

## MR04-009

The L1 skill involves enabling the projector (device 'c') for all presentations, as evidenced by its consistent inclusion in successful setups across cases with 'presentation' true. Additional devices like the video conferencing terminal ('d') are required when remote attendees are present, while large meetings (large_meeting true) often include background music ('x') or decorative lights ('y'). Training sessions (training true) may require the lectern amplification ('e'), and breakout groups (breakout_groups true) typically involve the shared whiteboard link ('f'). The final setup is confirmed via 'ready()', ensuring all device requirements align with the request's attributes.

## MR04-010

The Video conferencing terminal (device 'd') is always required for every booking, regardless of the group size, remote attendance, training status, or breakout groups. It is enabled in all cases and contributes to the process points, indicating it is a fixed requirement under the venue's setup policy. No other device is consistently tied to its activation, and it is enabled before any other devices in the sequence, ensuring it is part of the final on-list for readiness.

## MR04-011

The L1 skill for enabling device 'e' (Lectern amplification) is required when the booking involves a training session or when a presentation is planned. This is evidenced by multiple cases where 'e' was enabled successfully in scenarios with training (regardless of presentation) and in cases with a presentation (even without training). The device is consistently added in these contexts, aligning with the need for amplification during structured sessions or when visual content is shared. However, 'e' is not always required, as some cases with training or presentation failed to include it, indicating that additional factors (e.g., breakout groups, remote attendees) may influence its necessity. The skill emphasizes that 'e' is conditionally required based on the presence of a training session or a planned presentation, with no direct dependency on group size or remote attendance.

## MR04-012

The L1 skill for this bucket is to enable the Shared whiteboard link (device 'f') exclusively when breakout_groups is true. This device is consistently enabled in all scenarios where breakout_groups is true, with reward 1 for correct enables and 0 for incorrect ones. The single cross_feedback counterexample (enabling 'f' when breakout_groups was false) confirms the rule's validity by showing the 0 reward for incorrect enables. Other devices show inconsistent patterns, but 'f' depends solely on breakout_groups. Training, presentation, and remote attendance do not influence this condition. The applicable condition is breakout_groups being true, with reward 1 for correct enables and 0 for incorrect ones.
