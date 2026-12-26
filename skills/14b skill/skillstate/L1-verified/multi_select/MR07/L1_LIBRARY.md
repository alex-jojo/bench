# L1 Skill Library

## MR07-001

Enabling the projector (c) is rewarded when presentation is true, but task success depends on aligning with other attributes like remote_attendees (d) and large_meeting (f). The video conferencing terminal (d) is required when remote_attendees is true, and the shared whiteboard (f) may be critical for large groups. However, explicit rules linking devices to attributes are unclear, as seen in R19 where projector (c) was unnecessary despite a presentation. Task success requires precise alignment with attributes, but untested conditions like breakout_groups or training may affect device requirements. The reward for enabling c does not guarantee task success without confirming all required devices.

## MR07-002

The video conferencing terminal (d) is required only when remote_attendees is true, as evidenced by the counterexample where enabling d earned a reward of 1 in the presence of remote attendees. In other cases, enabling d without remote attendees yields 0. Training sessions with presentations and breakout groups typically require the projector (c), lectern amplification (e), and shared whiteboard (f). Large groups necessitate the door occupancy sign (b) and main lighting (a). Decorative lights (y) are optional and may lead to task failure if included unnecessarily. The success of the task hinges on aligning device selections with specific attributes: remote_attendees for d, training/presentation/breakout_groups for c/e/f, and large_meeting for a/b, while avoiding unrequired additions like y.

## MR07-003

Device 'e' (Lectern amplification) is required when training or presentation is true, as evidenced by reward 1 in counterexamples where either was true. Device 'f' (Shared whiteboard link) is required when breakout_groups is true, as it was rewarded in such scenarios. However, some counterexamples show 'e' earning reward 1 despite training/presentation being false, contradicting the original claim. The policy may require 'e' under additional conditions or the original rule may be incomplete. 'f' remains consistently tied to breakout_groups. Other devices' conditions remain uncertain due to limited evidence.

## MR07-004

The L1 skill identifies that enabling device 'f' (Shared whiteboard link) was attempted in all three cases, but task success was not achieved, indicating missing or incorrect devices. Device 'f' was added when training sessions or presentations were involved (R10, R12, R16), but co-occurring devices varied (e.g., 'a', 'c', 'd', 'e' in R10; 'b', 'y' in R12; 'a', 'b', 'c', 'd' in R16). No consistent pattern links 'f' to specific attributes, and the lack of task success suggests other required devices were either unenabled or incorrectly included, as per the policy's requirement for exact device sets based on attributes like training, presentation, group size, and remote attendance.

## MR07-005

In this bucket, enabling device 'x' (Background music) was attempted in both cases (R04 and R20) but resulted in zero reward, indicating it was not a required device for task success. The initial conditions included small/large groups, remote attendance, training status, and breakout groups, but no direct correlation between these attributes and device 'x' was observed. In R20, device 'f' (Shared whiteboard link) was already enabled before adding 'x', suggesting 'f' might be conditionally required. However, neither case achieved task success, implying additional devices or conditions (e.g., specific attribute combinations) are necessary. The lack of reward for 'x' and the failure to complete the task highlight that device selection depends on unobserved factors beyond the tested scenarios.

## MR07-006

The rule that enabling 'y' (Decorative lights) is required during training sessions is contradicted by observed cases where training was true but enabling 'y' earned zero reward (e.g., R04, R12, R15). The policy requires devices based on attributes, not device names, and the training attribute alone does not guarantee 'y' is required. Historical records show that 'y' was enabled in training sessions but failed when other conditions (e.g., no presentation, no remote attendees) were unmet, suggesting additional attributes may be required. The immediate reward for enabling 'y' in training scenarios is 0, as per the errors, invalidating the proposed rule.

## MR07-007

The L1 skill involves recognizing that enabling device 'a' (Main lighting) is consistently required across all cases, likely as a baseline for any booking. Additional devices depend on specific attributes: 'd' (Video conferencing terminal) is needed when remote attendees are present, 'c' (Projector) for presentations, 'e' (Lectern amplification) for training sessions, and 'f' (Shared whiteboard link) for breakout groups. However, the exact combination varies, and some cases include extra devices (e.g., 'b', 'x', 'y') without clear attribute links, suggesting that the policy may require further analysis beyond direct attribute-device mappings.

## MR07-008

The L1 skill for enabling device 'b' (Door occupancy sign) must account for scenarios where breakout_groups are present, regardless of remote_attendees or training. Historical errors show that 'b' was expected to reward 1 even when remote_attendees/training were absent but breakout_groups were active, indicating the policy requires 'b' when breakout_groups are true. The original rule missed this context, leading to contradictions. The reward for 'b' depends on breakout_groups being true, or remote_attendees/training being true. This condition aligns with all observed cases where 'b' was expected to reward 1, including instances with presentations, large groups, or breakout groups without remote attendance or training.

## MR07-009

The L1 skill involves enabling devices based on specific meeting attributes. Projector (c) is required only when presentation=true. Video conferencing terminal (d) is needed when remote_attendees=true. Training sessions (training=true) require Lectern amplification (e) and Shared whiteboard link (f). Main lighting (a) and Door occupancy sign (b) may be defaults but are not strictly tied to attributes. Enabling unnecessary devices like Decorative lights (y) causes failure. Success depends on matching the exact set of required devices to the meeting's attributes, with no room for extra or missing items. Counterexamples confirm that enabling c when presentation=false results in zero reward, validating the rule.

## MR07-010

The L1 skill involves enabling the video conferencing terminal (device d) whenever remote attendees are present, as it is consistently rewarded in cases with remote participation. Additional devices like main lighting (a), door occupancy sign (b), projector (c), lectern amplification (e), and shared whiteboard link (f) are required based on other attributes: presentation necessitates projector and shared whiteboard, training sessions require lectern amplification, large groups need lighting and occupancy signs, and breakout groups demand the shared whiteboard. Success depends on matching these attribute-specific device requirements, with device d being universally critical for remote attendees.

## MR07-011

The L1 skill for device 'e' (Lectern amplification) is to enable it whenever a presentation is planned or a training session is occurring, regardless of other factors like group size, remote attendance, or breakout groups. This is supported by cases where 'e' was successfully enabled in scenarios with presentations (e.g., R02, R05, R07) or training sessions (e.g., R03, R08, R11), and failures often stemmed from missing other required devices rather than 'e' itself. The device is consistently required for audio support during presentations or training, aligning with the task's need for amplification in these contexts.

## MR07-012

The L1 skill involves recognizing that enabling device 'f' (Shared whiteboard link) is required when the booking includes a presentation (presentation: true) or breakout groups (breakout_groups: true), as observed in cases like R06, R07, and R08 where task_success was achieved with 'f' enabled. However, success also depends on other attributes: for example, remote_attendees (e.g., R04, R07) necessitates devices like 'd' (Video conferencing terminal), and training sessions (e.g., R11, R19) may require additional devices like 'e' (Lectern amplification). The presence of 'f' alone is insufficient; the final on-list must align with the specific combination of attributes (e.g., large_meeting, training, remote_attendees) to ensure all required devices are enabled and no extras are present, as seen in failed cases like R15 and R20 where missing or incorrect devices caused failure.
