# L1 Skill Library

## MR12-001

In this task, enabling device 'c' (Projector) is a common action but does not guarantee success, as evidenced by zero rewards in multiple cases. The final 'ready' calls failed due to incomplete configurations, indicating additional devices are required based on meeting attributes. For example, training sessions (R13, R15) necessitate devices like 'd' (Video conferencing terminal) and 'e' (Lectern amplification), but even these failed without other attributes like breakout groups or remote attendance being addressed. The pattern shows that while 'c' is a step, success depends on specific conditions: training, group size, remote participation, and breakout groups. The skill requires evaluating these attributes to determine the full required set of devices for task success.

## MR12-002

The L1 skill involves recognizing that enabling device 'd' (Video conferencing terminal) is conditionally required when remote_attendees is true, as evidenced by counterexamples where reward=1 for 'd' in scenarios with remote attendees (e.g., R09, R10). However, historical examples (R08, R10) where 'd' earned 0 despite remote_attendees=true contradict this, suggesting policy rules may depend on additional attributes like training or presentation. The skill's initial claim that 'd' is not required in such cases is invalid, as counterexamples confirm 'd' is required when remote_attendees=true, regardless of other factors. Devices like 'e' (training) and 'c' (presentation) are also conditionally required, but their necessity depends on specific attributes. The uncertainty arises from conflicting historical records and the lack of explicit policy rules for device requirements beyond remote_attendees.

## MR12-003

The L1 skill involves identifying required devices based on booking attributes. From evidence, 'Main lighting' (a) and 'Door occupancy sign' (b) are always required. 'Projector' (c) is required for training or presentations. 'Video conferencing terminal' (d) is needed for remote attendees or presentations. 'Lectern amplification' (e) is enabled in all cases, but rewards vary, suggesting it may be required regardless of attributes. 'Shared whiteboard link' (f) is used in training or presentation scenarios. Uncertainties remain about e's universal requirement and d's exclusion in some cases (e.g., R15). The policy likely ties devices to combinations of attributes like training, presentation, or breakout groups, but exact rules for e and d require further validation.

## MR12-004

In the observed cases, enabling device 'f' (Shared whiteboard link) was attempted but did not result in task success, indicating it may not be required under the given conditions. Devices 'a' (Main lighting) and 'b' (Door occupancy sign) were consistently enabled across all cases, suggesting they are always required. Other devices like 'c' (Projector), 'd' (Video conferencing terminal), 'e' (Lectern amplification), and 'y' (Decorative lights) were conditionally enabled based on attributes such as presentation, remote attendance, training, and breakout groups. However, the exact required devices depend on combinations of the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups), with no single device consistently linked to a specific attribute across all cases.

## MR12-005

In this scenario, enabling non-required devices like 'x' (Background music) does not earn rewards, as seen in cases R08 and R09 where 'x' was added but no reward was given. The required devices depend on attributes such as meeting type (training, presentation), group size (large_meeting), and setup (breakout_groups). For example, in R08 (large group, no training, breakout groups), the final on-list included 'a', 'b', 'c', 'd', 'f', 'x', but task_success was false, indicating missing or extra devices. Similarly, R09 (training session with presentation) had 'a', 'b', 'c', 'd', 'e', 'x' but also failed. This highlights that enabling devices must strictly align with the room's policy and the meeting's attributes, and incorrect or unnecessary devices (like 'x') do not contribute to success, even if they are added. The skill emphasizes evaluating each device's necessity based on the five attributes and ensuring the final on-list matches exactly the required set.

## MR12-006

In this task, the required devices depend on specific attributes of the booking. When remote attendees are present (remote_attendees = true), the Video conferencing terminal (d) is enabled, as seen in case R05. For breakout groups (breakout_groups = true), the Shared whiteboard link (f) is used instead, as in case R17. Training sessions (training = true) do not directly correlate with specific devices, but presentations (presentation = true) require the Projector (c). The Door occupancy sign (b) and Main lighting (a) are consistently enabled across cases, likely as standard setup. Decorative lights (y) are also frequently enabled, possibly for ambiance. The absence of a device in a failed episode indicates it's not required under those conditions. These patterns are derived from the observed cases where device selections aligned with the booking's attributes, such as remote access, group size, and session type.

## MR12-007

The L1 skill involves recognizing that enabling device 'a' (Main lighting) is frequently required across various scenarios, particularly when the request includes training sessions, breakout groups, or remote attendees. Historical data shows that 'a' is often part of the correct device set, but success depends on precise combinations without unnecessary devices. For instance, in cases with training or breakout groups, 'a' is typically enabled alongside other devices like 'b' (Door occupancy sign) or 'd' (Video conferencing terminal), but adding extra devices (e.g., 'y' in R05) leads to failure. The skill requires identifying 'a' as a common requirement while ensuring no additional devices are included beyond those explicitly needed based on the session type and group dynamics.

## MR12-008

The L1 skill involves recognizing that enabling device 'b' (Door occupancy sign) is a critical step in most scenarios, but task success depends on the correct combination of other devices. Observations show that 'b' is often paired with 'a' (Main lighting) and 'f' (Shared whiteboard link) for success, while adding non-essential devices like 'y' (Decorative lights) or 'x' (Background music) leads to failure. The skill requires identifying the minimal required set, ensuring 'b' is enabled, and avoiding extraneous devices based on the initial request's context (e.g., group size, remote attendance, training status). Successful cases typically include 'a' and 'f' with 'b', whereas failures often involve incorrect additions or omissions of key devices.

## MR12-009

The L1 skill involves selecting required devices based on the booking's attributes: enable projector (c) for presentations, video conferencing terminal (d) for remote attendees, and lectern amplification (e) or shared whiteboard (f) for training sessions. Avoid adding unnecessary devices like decorative lights (x) or background music (y). Verify that all enabled devices align with the request's attributes (e.g., presentation, remote_attendees, training, large_meeting, breakout_groups) and match successful historical configurations, such as including 'c' for presentations and 'd' for remote access, while ensuring no extra devices are included.

## MR12-010

Enabling device 'd' (Video conferencing terminal) is required exclusively when remote_attendees is true. All in_bucket examples with remote attendees (true) received +1 for enabling 'd', while cross_feedback counterexamples with remote_attendees false (all in-person) earned 0 for enabling 'd', confirming this condition. Other attributes like training, presentation, or breakout groups do not independently affect 'd's requirement. The policy aligns with the reward pattern: 'd' is required iff remote_attendees is true, and no other conditions override this rule.

## MR12-011

Enabling device 'e' (Lectern amplification) is required when the booking is a training session, as evidenced by cases (R04, R09, R11, R14, R20) where training was explicitly true and 'e' was enabled, correlating with successful task outcomes in scenarios with training sessions. In non-training cases (e.g., R06), 'e' was enabled but the task failed, indicating it is not required for regular meetings. The presence of 'e' in successful training setups (e.g., R04, R14) and its absence in failed non-training cases (R06) confirms its conditional requirement based on the training attribute.

## MR12-012

Enabling device 'f' (Shared whiteboard link) is required when breakout groups are true, as observed in all cases where 'split into breakout groups' was explicitly stated in the request. This pattern holds across varying group sizes (small/large), presence of remote attendees, and training session status, indicating that breakout_groups is the sole consistent condition for requiring device 'f' in this bucket.
