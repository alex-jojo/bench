# L1 Skill Library

## MR09-001

The L1 skill for this bucket involves enabling the projector (device 'c') when 'training' or 'presentation' is true, the video conferencing terminal (device 'd') when 'remote_attendees' is true, and the shared whiteboard link (device 'f') when 'breakout_groups' is true. Main lighting ('a') and door occupancy sign ('b') are not consistently required, as evidenced by counterexamples where they were not enabled despite initial assumptions. Decorative lights ('y') are not explicitly tied to any attribute. Rewards for 'c' align with training/presentations, 'd' with remote attendance, and 'f' with breakout groups. The projector is not exclusive to training, as it was enabled for non-training sessions with presentations. The video conferencing terminal's use in non-remote cases contradicts its assumed requirement, but rewards suggest it is tied to remote attendance. The shared whiteboard link is consistently enabled for breakout groups. Other devices lack clear rules based on the evidence.

## MR09-002

For large meetings (large_meeting=true), main lighting (a) and door occupancy sign (b) are always required. Video conferencing terminal (d) is required when remote_attendees=true, but may also be enabled in training sessions (training=true) regardless of remote_attendees. Shared whiteboard link (f) is required for breakout_groups=true. Presentation (presentation=true) may require projector (c) but is not guaranteed. Training (training=true) introduces uncertainty, as devices like d can be enabled without clear rules. The fixed policy prioritizes foundational devices for large groups, with optional additions based on remote attendance or breakout groups. Conditions remain uncertain when training is involved, as evidence shows inconsistent device selection for training sessions with varying attributes. The reward for enabling d is not strictly tied to remote_attendees but may depend on other factors like training or presentation, though this is not consistently defined.

## MR09-003

The lectern amplification (device e) is required only during training sessions, as evidenced by its consistent activation in those scenarios. While it was enabled in some training cases with rewards, it was not required in regular meetings, indicating a conditional dependency on the training attribute. The fixed setup policy likely includes device e for training, but its necessity in non-training scenarios remains unconfirmed due to insufficient data. The reward for enabling e in training sessions supports its relevance, but its universal requirement across all meeting types cannot be definitively established from the observed examples.

## MR09-004

The shared whiteboard link (device 'f') is required when remote_attendees is true, but this condition is contradicted in some cases. For example, when remote_attendees=true and training=true, enabling 'f' resulted in a reward of 0, suggesting it is not required. However, in other scenarios with remote_attendees=true, 'f' may still be required. The evidence is inconsistent, leaving the exact conditions uncertain. The primary factor appears to be remote_attendees, but other attributes like training or presentation may influence the requirement, though their specific roles remain unclear.

## MR09-005

The immediate reward is 0 because enabling Background music (x) was unnecessary. The conditions specify a training session (requiring projector c and lectern e), a presentation (needing lectern e), and remote attendees (triggering video conferencing terminal d). Large_meeting alone does not mandate x when other devices like d and c are already required. The policy prioritizes device activation based on overlapping attributes, and x is not needed here, making the action incorrect.

## MR09-006

Enabling device 'y' (Decorative lights) in all three cases was incorrect, as the expected reward was 0. The pattern shows 'y' is universally enabled but not required by the attributes. The reward depends on whether the device is part of the required set, which varies based on attributes like training, group size, and remote attendance. Since 'y' was not necessary in any of the scenarios, the immediate reward for enabling it was 0 in all cases.

## MR09-007

The L1 skill for device selection involves enabling main lighting (a) always. For remote attendees, enable the video conferencing terminal (d). For presentations, activate the projector (c) and lectern amplification (e). Breakout groups require the shared whiteboard link (f), and training sessions necessitate the door occupancy sign (b). These decisions align with the observed patterns in historical cases, where devices are enabled based on specific attributes like remote attendance, presentation needs, breakout groups, and training sessions, ensuring the room is properly configured for the event.

## MR09-008

The L1 skill involves enabling the Door occupancy sign (device 'b') when there are remote attendees or a large group, as observed in 19 cases. Video conferencing terminal (device 'd') is consistently enabled for remote attendees, while projector (device 'c') is required for presentations. Training sessions often require additional devices like lectern amplification (device 'e') or shared whiteboard link (device 'f') when breakout groups are involved. The fixed setup policy dictates that 'b' is always required for remote attendance or large groups, with other devices enabled based on specific attributes like presentation, training, and breakout groups.

## MR09-009

The Projector (device 'c') is required if and only if a presentation is planned, as evidenced by its consistent inclusion in successful setups when 'presentation' is true (reward 1) and exclusion when 'presentation' is false (reward 0). This condition holds regardless of other attributes like training, group size, or remote attendance. The reward pattern aligns with the observed success in task completion when 'c' is enabled for presentations, while enabling it without a presentation results in a zero reward, confirming its necessity is exclusively tied to the 'presentation' attribute. No other attributes influence its requirement, and all counterexamples involve cases where 'presentation' is false, validating the rule's exclusivity to this condition.

## MR09-010

The Video conferencing terminal (device 'd') is required when there are remote attendees or when the session is a training session with breakout groups. This is based on observed cases where enabling 'd' was part of successful setups in scenarios involving remote participation or training with breakout groups, even in the absence of remote attendees. The decision aligns with the policy that device requirements are determined by the attributes of the request, not by the device's name alone.

## MR09-011

Device 'e' (Lectern amplification) is required for all training sessions that include a presentation, regardless of group size or remote attendance. This is evidenced by cases R09, R10, and R19, where 'e' was enabled alongside other devices and confirmed as part of the required setup for successful task completion. The presence of a presentation and training status consistently correlates with 'e' being enabled, while attributes like group size or remote attendees do not override this requirement.

## MR09-012

The shared whiteboard link (f) is required only when breakout groups are present, regardless of remote attendees. The video conferencing terminal (d) is needed for remote attendees. The projector (c) is necessary for presentations. The door occupancy sign (b) is enabled for large groups. Main lighting (a) is standard. Counterexamples show device f may be enabled without breakout groups but still receive a zero reward, so its condition remains uncertain. The revised rule prioritizes breakout groups as the primary trigger for f, while d and c are clearly tied to remote attendees and presentations respectively.
