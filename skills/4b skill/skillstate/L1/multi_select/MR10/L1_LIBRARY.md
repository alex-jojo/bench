# L1 Skill Library

## MR10-001

The required devices are determined by the booking attributes: training (true) necessitates the projector (c) and lectern amplification (e) for presentations. Remote attendees (true) require the video conferencing terminal (d). Breakout groups (true) mandate the shared whiteboard link (f). Large meetings (true) add the main lighting (a) and background music (x). The fixed setup policy ensures these devices are enabled based on attribute intersections, with the final on-list validated via the 'ready' action. Device selections are context-dependent, not strictly named, and must align with the task's success criteria.

## MR10-002

The required devices depend on the attributes of the booking. For breakout groups (true), the video conferencing terminal (d) is essential. For large meetings (true), the shared whiteboard link (f) and background music (x) are needed. Presentation (true) requires the projector (c). In-person attendance (remote_attendees false) necessitates main lighting (a) and door occupancy sign (b). Breakout groups (true) also require the video conferencing terminal (d). These devices are selected based on the attributes, with the final on-list validated against the task's success criteria.

## MR10-003

The required devices depend on the booking attributes: 'e' (Lectern amplification) is enabled when a presentation is planned. In training sessions, 'f' (Shared whiteboard link) is required, while 'c' (Projector) and 'd' (Video conferencing terminal) are needed for presentations and remote attendees. Breakout groups necessitate 'd' and 'x' (Background music), while 'a' (Main lighting) and 'b' (Door occupancy sign) are always enabled. 'e' is added in all cases with a presentation, but final on-lists must align with task_success, which is determined by the complete set of required devices, not just individual enables.

## MR10-004

The required devices are determined by the booking attributes: 'a' (Main lighting) and 'c' (Projector) are always required. 'f' (Shared whiteboard link) is required for training sessions. 'b' (Door occupancy sign) is required for large meetings. 'd' (Video conferencing terminal) is required for remote attendees. 'e' (Lectern amplification) is required for presentations. 'y' (Background music) is required when both presentation and remote attendees are true. Devices are enabled one at a time, and the final 'ready()' call confirms the correct set of devices.

## MR10-005

The required devices are determined by the attributes of the booking: training, presentation, remote_attendees, large_meeting, and breakout_groups. For training sessions, the projector (c) and whiteboard link (f) are essential. Remote attendees necessitate the video conferencing terminal (d). Breakout groups require the whiteboard link (f). Large meetings may include background music (x). Presentations demand the lectern amplification (e). Devices are enabled based on these attributes, with background music (x) often included for remote sessions. The final on-list must match the required devices as per the attributes, ensuring all necessary equipment is activated before confirming readiness.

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
