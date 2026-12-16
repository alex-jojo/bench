# L1 Skill Library

## MR07-001

The L1 skill for device selection involves enabling the projector (c) and shared whiteboard link (f) when breakout groups are required, the video conferencing terminal (d) when remote attendees are present and training is active, and the door occupancy sign (b) for large meetings. Main lighting (a) is always enabled. These patterns are derived from observed cases where these devices were consistently added for specific attribute combinations, though task_success remained false in all instances, indicating potential discrepancies in the policy or additional unobserved factors.

## MR07-002

The L1 skill involves enabling the video conferencing terminal (d) when the booking includes a training session or breakout groups, and activating the projector (c) and lectern amplification (e) when a presentation is planned. Main lighting (a), door occupancy sign (b), and decorative lights (y) are consistently enabled across all cases, while the shared whiteboard link (f) is included in all scenarios, indicating it is always required. The final confirmation requires all specified devices to be enabled before marking the room as ready, with device d being a critical component for training sessions and breakout groups, and c/e for presentations.

## MR07-003

In MR07-003, enabling device 'e' (Lectern amplification) yielded a reward of 0, indicating it was unnecessary for the task. The initial setup included 'a' (Main lighting), 'b' (Door occupancy sign), and 'c' (Projector), which are likely always required. The final on-list added 'f' (Shared whiteboard link) after a 'ready' call, but the task failed (task_success: false). This suggests that while 'f' may be required for breakout groups (as indicated by the request), other devices or conditions were missing. The case highlights that devices like 'e' should be avoided unless explicitly needed, and that even with 'f' enabled, the setup may still lack critical components for success. Evidence from step/4 (action_id) and case R01 (outcome) supports this pattern.

## MR07-004

The L1 skill involves enabling the shared whiteboard link (device f) for all training sessions, regardless of other attributes. The video conferencing terminal (device d) is required when remote attendees are present. The door occupancy sign (device b) is always enabled. The projector (device c) and lectern amplification (device e) are conditionally enabled based on presentation needs and group size, while decorative lights (device y) are added for large groups with remote attendees. The main lighting (device a) is consistently on, and breakout groups do not influence device selection. Each device is enabled according to at most two attributes, with training and remote attendance being the primary drivers.

## MR07-005

The L1 skill involves enabling devices based on specific attributes: Video conferencing terminal (d) is required when remote_attendees is true, Lectern amplification (e) is needed for training sessions, Shared whiteboard link (f) is enabled for breakout groups, and Background music (x) and Decorative lights (y) are part of the standard setup. Devices are activated one at a time, with the final confirmation via 'ready()' ensuring all required devices are enabled. The policy prioritizes attribute-driven device selection over fixed setups, with training and remote attendance directly influencing device requirements, while breakout groups necessitate collaborative tools like the shared whiteboard.

## MR07-006

The L1 skill involves enabling the 'Decorative lights' (device 'y') as part of the room setup, particularly in training sessions with remote attendees, regardless of group size. However, this action alone does not guarantee task success, as the final required devices depend on attributes like presentation, breakout groups, and training status. The reward for enabling 'y' is partial (points increase) but not conclusive, indicating it is a necessary step in some scenarios but not sufficient on its own. The skill highlights that 'y' is consistently enabled in training-related cases, yet the complete device list varies based on the specific combination of attributes (e.g., large/small group, remote attendance, breakout groups).

## MR07-007

The L1 skill involves enabling the main lighting ('a') first, followed by additional devices based on specific attributes: if a presentation is planned, enable the projector ('c') or video conferencing terminal ('d'); if remote attendees are present, enable the video conferencing terminal ('d'); for training sessions, enable the lectern amplification ('e'); if breakout groups are formed, enable the shared whiteboard link ('f'); and for large groups, enable the door occupancy sign ('b') or background music ('x'). This ensures all required devices are activated according to the room's setup policy, with 'a' always being the first device enabled.

## MR07-008

The device 'b' (Door occupancy sign) is required when remote_attendees is true. This is evidenced by multiple successful outcomes where enabling 'b' was part of the required devices when remote attendees were present, aligning with the need to manage room occupancy for virtual participants. Cases where 'b' was enabled alongside remote_attendees, regardless of other attributes, showed higher success rates, indicating a direct correlation between remote attendance and the necessity of the door occupancy sign.

## MR07-009

The L1 skill for this bucket is to enable the projector (device 'c') whenever a presentation is planned. Across all cases, device 'c' was consistently enabled in scenarios where 'presentation' is true, regardless of other attributes like remote attendees, training, or breakout groups. This indicates that the projector is required solely based on the presence of a presentation, as it is the only common attribute across all successful enablements of device 'c'.

## MR07-010

The L1 skill for this bucket involves enabling the Video conferencing terminal (device 'd') whenever remote_attendees is true, as evidenced by its consistent inclusion in successful on-lists across multiple cases. This device is required in all scenarios with remote participants, regardless of other attributes like presentation or breakout groups. Additional devices such as Main lighting ('a') and Lectern amplification ('e') are often enabled in conjunction with 'd', particularly when there is a presentation. However, the core pattern is that 'd' is always necessary for remote_attendees, and its activation is rewarded with a 1-point reward in each case where it is part of the correct final configuration.

## MR07-011

The L1 skill for this bucket is to enable the 'e' (Lectern amplification) device whenever there is a presentation, remote attendees, or a training session. This decision is based on observed patterns in historical cases where 'e' was successfully enabled in scenarios involving a presentation (e.g., R02, R06, R07, R08, R13, R18), remote attendees (e.g., R02, R05, R07, R08, R13, R17), or training sessions (e.g., R03, R05, R08, R11, R13, R18). The device is consistently enabled in these contexts, aligning with the need for amplification in meetings with remote participation, presentations, or training sessions. However, it is not required in all cases with these attributes, indicating that additional factors (e.g., breakout groups, group size) may influence its necessity, but the primary trigger appears to be the presence of a presentation, remote attendees, or training sessions.

## MR07-012

The Shared whiteboard link (device f) is required when breakout groups are planned. This device is consistently enabled across all cases where attendees split into smaller groups, regardless of other factors like group size, remote participation, or training sessions. The presence of breakout groups directly triggers the need for this device, as evidenced by its activation in every scenario involving group splits.
