# L1 Skill Library

## MR10-001

The required devices are determined by the explicit attributes: presentation (true) necessitates projector (c) and lectern amplification (e). Remote attendees (true) require video conferencing terminal (d). Breakout groups (true) mandate shared whiteboard link (f). Large meetings (true) add main lighting (a) and background music (x). Training (true) is not a direct requirement for c/e but is contextually linked to presentation. The policy prioritizes attribute intersections over named attributes, with the final on-list validated via 'ready'. Counterexamples show that breakout_groups (true) requires f, and large_meeting (true) requires x, despite conflicting on-lists. The skill's claim about training (true) requiring c/e was contradicted by feedback examples where presentation (true) alone justified enabling c. The correct conditions are based on the explicit attributes: presentation, remote_attendees, breakout_groups, and large_meeting, not training.

## MR10-002

The required devices depend on the attributes of the booking. Breakout groups (true) require the video conferencing terminal (d). Large meetings (true) necessitate shared whiteboard link (f) and background music (x). Presentation (true) requires the projector (c). In-person attendance (remote_attendees false) mandates main lighting (a) and door occupancy sign (b). Breakout groups (true) also require the video conferencing terminal (d). These devices are selected based on the attributes, with the final on-list validated against the task's success criteria. However, counterexamples show that enabling 'd' when breakout_groups is false (reward 1) contradicts the policy, indicating the rule is not fully consistent with observed outcomes.

## MR10-003

The required devices are determined by the booking attributes. 'e' (Lectern amplification) is enabled only when a presentation is planned. 'f' (Shared whiteboard link) is required for training sessions, regardless of other factors. 'c' (Projector) and 'd' (Video conferencing terminal) are needed for presentations and remote attendees. Breakout groups require 'd' and 'x' (Background music). 'a' (Main lighting) and 'b' (Door occupancy sign) are always enabled. 'e' is added only when 'presentation' is true, and final on-lists must match the complete set of required devices, not just individual enables. Claims about 'f' being conditional on training are contradicted by examples where 'f' is not enabled in training without a presentation. 'e' must be enabled only when 'presentation' is true, as per the explicit rule.

## MR10-004

The required devices are determined by the booking attributes: 'a' (Main lighting) and 'c' (Projector) are always required. 'f' (Shared whiteboard link) is required for training sessions. 'b' (Door occupancy sign) is required for large meetings. 'd' (Video conferencing terminal) is required for remote attendees. 'e' (Lectern amplification) is required for presentations. 'y' (Background music) is required when both presentation and remote attendees are true. Devices are enabled one at a time, and the final 'ready()' call confirms the correct set of devices.

## MR10-005

The required devices are determined by the attributes: training (c, f), remote_attendees (d), breakout_groups (f), large_meeting (x), and presentation (e). Background music (x) is only required if no other attributes override it. Reward is 1 only if the device is explicitly mandated by the attributes, not by default or indirect conditions. Incorrectly enabling x in scenarios where it’s not required (e.g., training with remote attendees or breakout groups) results in reward 0. The policy prioritizes explicit attribute matches over assumptions about 'large_meeting' alone. This resolves the previous errors by aligning predictions with the catalog’s explicit requirements rather than inferred needs. The rule ensures devices are enabled only when their names directly correspond to the booking’s attributes, as per the catalog and policy. The final on-list must match the required devices as per the attributes, ensuring all necessary equipment is activated before confirming readiness. The reward is 0 for invalid enables, 1 for correct ones. The error is corrected by validating device necessity against the attributes, not by default assumptions. The JSON is truncated to meet the token limit.

## MR10-006

The required devices are determined by the attributes: training (f), presentation (e or c), breakout groups (d), remote attendees (d), and large_meeting (a). For training sessions, shared whiteboard (f) is essential. Presentation requires amplification (e) or projector (c). Breakout groups and remote attendees necessitate video conferencing terminal (d). Large meetings may require main lighting (a). Devices are enabled based on these attributes, with no unnecessary additions. The final on-list must include exactly the devices derived from the attributes, ensuring no extra or missing devices.

## MR10-007

The Main lighting (device 'a') is always required for all bookings. Additional devices are enabled based on the following attributes: Video conferencing terminal ('d') is required for remote attendees or breakout groups; Lectern amplification ('e') is required for presentations or large meetings; Door occupancy sign ('b') is required for large meetings; Shared whiteboard link ('f') is required for breakout groups. Other devices like Projector ('c'), Background music ('x'), and Decorative lights ('y') are not consistently required and are enabled based on specific case outcomes, but 'a' is always enabled as a foundational requirement.

## MR10-008

Device 'b' (Door occupancy sign) should be enabled when remote_attendees is true, breakout_groups is true, or presentation is true. This is inferred from historical cases where 'b' was enabled in scenarios involving remote attendees, breakout groups, or presentations, aligning with the policy that device requirements are determined by the request attributes rather than device names. Enabling 'b' in these cases ensures the room is prepared for remote participation, group splitting, or presentations, as evidenced by the consistent inclusion of 'b' in successful task completions across multiple cases.

## MR10-009

The projector (device 'c') is required when a presentation is planned (presentation: true) and either a training session is occurring (training: true), the group is described as large (large_meeting: true), or remote attendees are present (remote_attendees: true). This is observed across multiple cases where 'c' was enabled in conjunction with these attributes, though the exact policy may vary based on the venue's fixed setup rules. The device is always added during the first valid enable_device call for a required device in these scenarios, with a reward of 1 for each successful activation.

## MR10-010

The Video conferencing terminal (d) is required in all successful cases, as it is enabled in every scenario where the room was confirmed ready. This device is consistently added in cases involving remote attendees, training sessions, or breakout groups, aligning with the policy that 'd' is always required. Other devices like 'a' (Main lighting) and 'e' (Lectern amplification) are conditionally enabled based on presentation or large meeting attributes, but 'd' is universally required across all valid outcomes. The device 'd' is the primary required device, with additional devices added based on specific attributes like training or breakout groups, but 'd' is always included in the final on-list for successful completions.

## MR10-011

The required devices are determined by the presence of training and presentation, which necessitate the projector (c) and lectern amplification (e). Remote attendees require the video conferencing terminal (d). Large meetings may require additional devices like main lighting (a) and door sign (b). However, the exact mapping is based on the cases where these devices were enabled in successful outcomes. The final on-list must include all required devices, and the skill reflects that the required devices are c, e, d, a, b, and possibly others based on the attributes.

## MR10-012

The Shared whiteboard link (f) is required when breakout_groups is true, or when presentation is true, or when remote_attendees is true. It is always enabled in scenarios involving breakout groups, and additionally when a presentation is planned or remote attendees are present. This is supported by historical cases where 'f' was enabled in all instances with breakout_groups (R02, R03, R10, R20), and in cases with presentation (R03, R20) or remote_attendees (R02, R10). The device is not required when breakout_groups is false, regardless of other attributes.
