# L1 Skill Library

## MR02-001

The required devices for a booking are determined by the attributes: training (projector 'c') when true, breakout groups (whiteboard 'f') when true, large_meeting (video conferencing 'd') when true, and remote_attendees (video conferencing 'd') when true. Main lighting 'a' and door occupancy sign 'b' are always required. Projector 'c' is also enabled in cases without training if other conditions (like breakout groups) apply. Video conferencing 'd' is required for large groups or remote attendees. Whiteboard 'f' is needed for breakout groups. These decisions are based on observed patterns from two cases, where 'c' was enabled in both despite varying training status, and 'd' was enabled in the large group case.

## MR02-002

The required devices are determined by the booking attributes. 'a' (Main lighting) is always enabled. 'd' (Video conferencing terminal) is required only when breakout_groups or training is true. 'e' (Lectern amplification) is required only when presentation is true. 'c' (Projector) and 'f' (Shared whiteboard link) are required only when presentation is true. 'b' (Door occupancy sign) is required only when breakout_groups is true. 'd' is not always enabled, and 'e' is not always on, as the skill's initial claims were contradicted by examples where 'd' was enabled without breakout/training and 'e' was on without a presentation. The final on-list must include 'a' always, with additional devices based on specific attributes.

## MR02-003

The required device 'e' (Lectern amplification) is not universally required, as evidenced by three cases where enabling it was not expected (reward 0). The initial claim of universal necessity is contradicted. Other devices depend on attributes: training requires projectors (c) and video conferencing (d); breakout groups necessitate video conferencing (d); remote attendees require video conferencing (d); presentations may add projectors (c). 'e' is only required in specific contexts (e.g., training with presentations), but its universal necessity is invalid based on the evidence. The policy must differentiate between scenarios where 'e' is needed versus when it is not.

## MR02-004

The required devices depend on the attributes: 'training' (true) necessitates the shared whiteboard link (f), 'presentation' (true) requires the projector (c) or whiteboard (f), 'remote_attendees' (true) demands the video conferencing terminal (d), and 'large_meeting' (true) may require additional lighting (a) or amplification (e). Breakout groups (true) may also require the whiteboard (f). The on-list must include exactly these devices, confirmed by the 'ready' action, with no extra or missing devices. The whiteboard (f) is required for training, presentation, or breakout groups, while video conferencing (d) is needed for remote_attendees. Lighting (a) or amplification (e) is optional for large_meetings. The skill's claim that f is 'consistently enabled' is invalid, as f may be required for breakout groups even without training. Remote_attendees (d) must be enabled regardless of other factors.

## MR02-005

The required devices for a booking depend on the attributes: presentation (true), remote_attendees (true), large_meeting (true), and breakout_groups (false). Based on the catalog and historical records, the necessary devices are 'a' (Main lighting) for large meetings, 'c' (Projector) for the presentation, 'd' (Video conferencing terminal) for remote attendees, and 'f' (Shared whiteboard link) for the presentation. These devices are enabled based on the policy that associates these attributes with the required setup, as evidenced by case R01 and R10 where 'a', 'c', 'd', and 'f' were included in the on-list, though task success was not confirmed in all instances.

## MR02-006

reward prediction for enabling 'y' (Background music) when not explicitly tied to attributes in the task definition, leading to expected 0 reward despite the catalog's universal inclusion of 'y'.

The rule is: 'y' is not required by any attribute in the task definition, so enabling it without a valid attribute (e.g., 'large_meeting' or 'training') results in 0 reward. Historical errors show that 'y' was enabled in cases where it was not actually required, leading to incorrect predictions of 1. The correct condition is that 'y' is only required if explicitly tied to an attribute, but since it is not, enabling it without such a link invalidates the reward. This aligns with the policy that options are not required merely by name, and the reward is 0 for unnecessary device enables.

## MR02-007

The required device 'a' (Main lighting) is always enabled in training sessions, as evidenced by all successful case outcomes where 'a' was present in the final on-list. This pattern holds across varying conditions (e.g., large/small groups, remote/in-person attendance, presentations, and breakout groups), indicating that 'a' is consistently required for training bookings. Other devices (e.g., 'c' for Projector, 'd' for Video conferencing terminal) are conditionally enabled based on specific attributes like presentations or remote attendees, but 'a' is universally required when 'training' is true.

## MR02-008

reward prediction for device 'b' enablement based on universal requirement policy, with corrected condition application for consistent cases and error resolution for contradictory scenarios where policy was not properly enforced in prior steps. The reward is 1 when 'b' is enabled as per the fixed policy, not dependent on other attributes. The error in the example was due to failure to recognize 'b' as a universally required device, leading to incorrect prediction of 0 instead of 1. The correct rule is: if the device is explicitly required by the fixed policy (e.g., 'b'), enabling it always earns a reward of 1, regardless of other attributes. This aligns with the 18 consistent cases and resolves the 1 contradicted case by enforcing the policy's universal requirement for 'b'. The prediction should be 1 for valid 'b' enablements, not 0.}

## MR02-009

The required devices for the booking are determined by the attributes of the request. The projector (c) is always required. For training sessions with a presentation, main lighting (a) and door occupancy sign (b) are enabled when the group is large. Video conferencing terminal (d) is required if remote attendees are present, and lectern amplification (e) is needed for presentations. Shared whiteboard link (f) is required for training sessions. Breakout groups necessitate additional devices like video conferencing terminal (d) and lectern amplification (e). The final on-list must include exactly these devices as confirmed by successful case outcomes, with the projector (c) consistently enabled across all scenarios.

## MR02-010

The required devices are determined by the booking attributes: Video conferencing terminal (d) is required only when both training is true and remote_attendees is true. Projector (c) and Lectern amplification (e) are required for presentations. Main lighting (a) and Door occupancy sign (b) are required for large meetings. Shared whiteboard link (f) is required for breakout groups. These devices are enabled based on the specific attributes of the booking, with the video conferencing terminal (d) required only for training sessions with remote attendees, and other devices added according to the presence of presentations, large meetings, or breakout groups. The initial claim that d is always required for training is contradicted by counterexamples where d was enabled in training sessions without remote attendees, resulting in zero rewards. The correct policy adjusts d's requirement to depend on both training and remote_attendees attributes.

## MR02-011

The device 'e' (Lectern amplification) is required when the booking involves a training session (training = true) or a presentation (presentation = true). It is also enabled in cases where the group is large (large_meeting = true) and remote attendees are present (remote_attendees = true), even if breakout groups are not planned. However, 'e' is not required for regular meetings without training or presentations. The device is always enabled during training sessions, regardless of presentation status, and is critical for ensuring audio support in large, remote-attended sessions.

## MR02-012

The Shared whiteboard link (f) is required when both breakout_groups and remote_attendees are true. This is supported by four consistent cases (R02, R07, R14, R19) where both attributes are true and 'f' is enabled. A counterexample (R20) shows that when remote_attendees is true but breakout_groups is false, enabling 'f' results in a 0 reward, confirming it is not required in this scenario. The policy aligns with the evidence: 'f' is only necessary when both attributes are true, as the device's name does not strictly dictate requirements but is selected based on contextual attributes. The reward for enabling 'f' in valid cases is 1, while 0 is given for unnecessary activation.
