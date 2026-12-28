# L1 Skill Library

## MR11-001

The projector (c) is always required for bookings, as evidenced by its inclusion in both R11 and R19. However, the policy allows for conditional activation of other devices based on attributes like training, large_meeting, and breakout_groups. The on-list must include 'c' and other devices based on the specific booking attributes. The skill's claim is consistent with historical records, but some feedback cases suggest ambiguity in device activation when attributes do not explicitly map to device requirements.

## MR11-002

The main lighting (a) is always required. For training sessions, the projector (c) and shared whiteboard (f) are needed. The video conferencing terminal (d) is enabled in both cases but may not be required. The shared whiteboard (f) is required for breakout groups and presentations. The final on-list must include a, c, and f, with additional devices based on specific attributes like presentation or remote attendees. The video conferencing terminal (d) is not consistently required and may be enabled in cases where it is not necessary, leading to task_success failures if not properly validated.

## MR11-003

Device 'e' (Lectern amplification) is required when the meeting is a training session or when breakout groups are planned. This is evidenced by cases where 'e' was enabled in training sessions (R08, R20) and in scenarios with breakout groups (R08, R13), despite varying other attributes like presentation or remote attendees. The policy indicates that device names do not strictly correlate with necessity, so the required status of 'e' is determined by these two conditions.

## MR11-004

The Shared whiteboard link (device 'f') is required for all training sessions, as evidenced by its consistent enablement in cases where 'training' is true. In R15 and R17 (training with presentation), 'f' was added alongside other devices, while in R20 (training without presentation), 'f' was enabled alone. This suggests 'f' is a mandatory device for training, regardless of presentation status. Other devices are context-dependent, but 'f' is always required when 'training' is true.

## MR11-005

The required devices are determined by the meeting attributes: training (true) requires projector (c) and amplification (e); remote_attendees (true) requires video conferencing terminal (d); breakout_groups (true) requires whiteboard link (f); large_meeting (true) requires main lighting (a); and presentation (true) requires background music (x). Devices are enabled based on these conditions, with no automatic inclusion of devices not explicitly tied to the attributes. The policy prioritizes training and breakout_group requirements, while background music is only enabled if a presentation is planned. All devices start off, and the final on-list must match exactly the required devices for success.

## MR11-006

reward prediction for enabling 'y' (Background music) when it's already on in the on-list, based on policy that 'y' is always enabled regardless of attributes. The reward is 0 for redundant enables, as the device is always required and not dependent on any attributes. The prediction incorrectly assumed 'y' was not required, but the policy explicitly states it's always on. The error arises from failing to recognize that 'y' is a fixed, always-enabled device, making subsequent enables unnecessary and rewardless. The correct condition is: if 'y' is already in the on-list, enabling it again does not meet the criteria for a required device, thus reward is 0. The proposed rule aligns with the catalog's fixed setup policy, not attribute-based dependencies. The error in prior predictions stemmed from misapplying attribute logic to a device with a fixed, unconditional requirement.

## MR11-007

The device 'a' (Main lighting) is always required for the booking. It is consistently enabled first in all cases, as evidenced by the reward given for its initial enablement and its presence in the on-list across all successful outcomes. Other devices are added based on specific attributes like training, large meeting, or breakout groups, but 'a' is a fundamental requirement that must be enabled first.

## MR11-008

The device 'b' (Door occupancy sign) is required in all scenarios involving training sessions, large groups, remote attendees, or breakout groups. It is consistently enabled in cases where a presentation is planned, regardless of group size or remote participation. The device is always added in steps where the request includes training, large meetings, or remote attendees, aligning with the policy that 'b' is necessary for these conditions. It is never required in non-training meetings without breakout groups or presentations.

## MR11-009

The required devices are enabled based on specific attributes: projector 'c' and lectern amplification 'e' when a presentation is planned, video conferencing terminal 'd' for remote attendees, door occupancy sign 'b' for large meetings, and shared whiteboard link 'f' for breakout groups. The counterexample confirms that the projector is only required when a presentation is explicitly planned, not as a default. Other devices are enabled strictly according to their respective conditions. The rule aligns with the evidence, as the counterexample validates that projector 'c' is not required without a presentation, while other devices are enabled as per their attributes. The skill’s conditions are consistent with the observed rewards and feedback.

## MR11-010

The video conferencing terminal (d) is required when remote_attendees is true or when training is true and presentation is true. It is not required in training sessions without remote attendees or presentations. This aligns with historical cases where 'd' was enabled in scenarios with remote attendees or training with presentations, but not in training without remote attendees or presentations. Counterexamples show 'd' was enabled without reward in cases lacking remote attendees or presentations, indicating it's not universally required. The fixed policy prioritizes remote access and training with presentations, but exceptions exist when those conditions aren't met.

## MR11-011

The required devices for the booking depend on the attributes: if training is true, presentation is true, remote_attendees is true, and large_meeting is true, then the required devices are a (Main lighting), b (Door occupancy sign), c (Projector), d (Video conferencing terminal), and e (Lectern amplification). These devices are enabled based on the presence of a training session, the need for a presentation, remote attendance, and a large group. The device 'e' (Lectern amplification) is consistently enabled in successful cases when a presentation is planned, while other devices like 'c' (Projector) and 'd' (Video conferencing terminal) are required for presentation and remote attendees, respectively. Main lighting (a) and door occupancy sign (b) are included when the group is large. The shared whiteboard (f) and background music (x) are not required in all cases and are omitted when not needed.

## MR11-012

Device 'f' (Shared whiteboard link) is required when breakout_groups is true, as evidenced by 4 out of 10 cases where breakout_groups was true and 'f' was enabled. This pattern holds across training and non-training sessions, with 'f' being enabled in scenarios involving breakout groups regardless of training status. However, 'f' is not required in cases where breakout_groups is false, as seen in 6 out of 10 instances where 'f' was not included in the final on-list.
