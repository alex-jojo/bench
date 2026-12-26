# L1 Skill Library

## MR05-001

The projector (device 'c') is required only when the 'presentation' attribute is true. This is supported by examples where enabling 'c' earned a reward of 1 when 'presentation' was explicitly true (e.g., cross_feedback cases) and 0 when 'presentation' was false (in_bucket examples). Other attributes like 'breakout_groups' or 'remote_attendees' do not independently trigger 'c' activation. The policy aligns with this: 'c' is not required for breakout groups, remote attendees, or training sessions unless 'presentation' is true. Cross-feedback examples where 'c' was rewarded when 'presentation' was true validate this rule, while cases with 'presentation'=false correctly show 'c' as unnecessary.

## MR05-002

In this bucket, enabling device 'd' (Video conferencing terminal) was not rewarded (0 points) in both cases, indicating it is not required when `remote_attendees` is false. The pattern shows that device 'd' is only relevant when remote attendees are expected, which was absent in both scenarios (R01: in-person only; R18: in-person only). The correct devices for these cases involved other tools like lighting (`a`), occupancy signs (`b`), and whiteboard links (`f`), but not video conferencing. This aligns with the policy that device names do not directly indicate requirements, and `d` is only needed for remote collaboration.

## MR05-003

Device 'e' (Lectern amplification) is required exclusively in training sessions, regardless of group size, remote attendance, or breakout groups. The reward of 1 in all training scenarios (e.g., R10, R16) confirms its necessity whenever training=true, contradicting earlier claims that it depends on remote_attendees or large_meeting. Non-training cases (in_bucket) consistently earn 0 for enabling 'e', validating its conditional requirement. The policy links device 'e' solely to the training attribute, not to other factors. Task success requires enabling 'e' in training sessions, even without remote attendees or large groups, as shown by counterexamples where reward=1 despite these conditions being absent. Device names do not directly indicate their conditions, but evidence confirms training=true is the sole determinant.

## MR05-004

The L1 skill involves analyzing the initial request to determine required devices based on attributes like training, presentation, remote_attendees, and breakout_groups. Historical data shows that enabling the shared whiteboard link (f) does not earn a reward, indicating it is not a required device. The projector (c) and lectern amplification (e) are consistently enabled in training sessions with presentations, suggesting they are required. The video conferencing terminal (d) is enabled when remote_attendees is true, as seen in R12. However, in cases where remote_attendees is false (e.g., R11 and R18), enabling d does not earn a reward, implying it is unnecessary. The final on-list must include all required devices, but incomplete lists (e.g., missing d in R11) lead to task failure. Observations indicate that device requirements are tied to specific attributes, not device names, and that the first valid enable for a required device earns a reward, while unnecessary devices do not.

## MR05-005

Enabling device 'x' (Background music) was attempted across four distinct scenarios with varying attributes (e.g., group size, attendance type, training status, presentation, breakout groups). In all cases, the reward for enabling 'x' was 0, and task success remained false after submission. The 'on' list included 'x' alongside other devices, but no consistent pattern linked 'x' to required device sets. This suggests device 'x' is not required under the observed conditions, as its inclusion did not align with successful task completion in any case.

## MR05-006

In this task, enabling device 'y' (Decorative lights) was attempted in two scenarios but did not earn a reward, indicating it is not required under the given conditions. The policy requires devices based on attributes like training, remote_attendees, and breakout_groups. For example, in R11 (training session with in-person attendees and breakout groups), devices 'a' (Main lighting), 'b' (Door occupancy sign), 'c' (Projector), 'e' (Lectern amplification), 'f' (Shared whiteboard link), and 'x' (Background music) were enabled, reflecting needs for training, presentations, and breakout groups. In R13 (large group with remote attendees and breakout groups), 'd' (Video conferencing terminal) was added for remote access, while 'x' was omitted. The presence of 'f' in both cases suggests it is required for breakout groups, and 'b' may be used for occupancy in large meetings. The fixed setup policy links device activation to specific attributes, with 'y' being unnecessary in both cases.

## MR05-007

Enabling device 'a' (Main lighting) yields a reward of 1 if the meeting includes a presentation, involves remote attendees, requires training, or uses breakout groups. These attributes directly correlate with the need for lighting adjustments. When none of these conditions are met, the reward is 0, as 'a' is not required. Historical examples confirm this pattern, such as cases where breakout groups or presentations triggered a reward despite other factors. The rule accounts for all observed scenarios where 'a' was necessary, aligning with the policy that device requirements depend on specific meeting attributes.

## MR05-008

The L1 skill involves recognizing that enabling device 'b' (Door occupancy sign) is frequently required across various scenarios, often alongside other devices based on specific meeting attributes. For instance, presentations typically require 'c' (Projector), remote attendees necessitate 'd' (Video conferencing terminal), training sessions involve 'e' (Lectern amplification), and breakout groups may include 'f' (Shared whiteboard link). Observing patterns in the data shows that 'b' is consistently enabled, while other devices are added contextually based on factors like group size, presentation plans, remote participation, and breakout group needs. Successful completion relies on correlating these attributes with the appropriate devices and ensuring all required ones are enabled before confirming the room is ready.

## MR05-009

The L1 skill involves recognizing that enabling the projector (device 'c') is required **only when a presentation is planned** (presentation: true), regardless of other factors like group size, remote attendance, training, or breakout groups. Historical records and in_bucket examples confirm that every successful episode with presentation: true included enabling 'c' (reward: 1), while counterexamples with presentation: false (e.g., R11, R12) showed enabling 'c' earned 0, confirming its exclusivity to presentations. No contradictions exist, as all cases align with this rule. Other devices may be required based on additional attributes, but 'c' is strictly tied to 'presentation' being true.

## MR05-010

Enabling the Video conferencing terminal (device 'd') is required whenever the request indicates remote attendees (remote_attendees = true), regardless of other attributes like meeting size, training status, or breakout groups. Historical records show that in all 11 cases where remote attendees were mentioned, device 'd' was successfully enabled and contributed to task success when combined with other required devices. However, device 'd' alone was insufficient for completion, as seen in cases like R06 and R12, where additional devices (e.g., 'a', 'e', 'f') were also needed based on context-specific requirements. The policy confirms that device 'd' is explicitly tied to remote_attendees, and its inclusion is mandatory whenever this condition holds true, even if other attributes vary.

## MR05-011

The L1 skill involves enabling the Lectern amplification (device 'e') for all training sessions, as it is consistently rewarded in every case where training is true. The Projector (device 'c') is required when a presentation is planned, and the Video conferencing terminal (device 'd') is needed for remote attendees. Main lighting (device 'a') and Door occupancy sign (device 'b') are required for breakout groups, regardless of group size, while the Shared whiteboard link (device 'f') is occasionally used in presentations or breakout scenarios. The pattern shows that device 'e' is always required for training, and other devices are conditionally enabled based on specific attributes like presentation, remote attendance, or breakout groups.

## MR05-012

Enabling device 'f' (Shared whiteboard link) is rewarded when breakout_groups and remote_attendees are both true. In all in_bucket examples where this combination was present, enabling 'f' earned a reward of 1, while the counterexample (where remote_attendees was false despite breakout_groups) resulted in a reward of 0. Other attributes like presentation, training, or group size did not independently affect the reward for 'f'. Task success required additional devices beyond 'f', but its individual reward depended solely on the conjunction of breakout_groups and remote_attendees being true.
