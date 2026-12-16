# L1 Skill Library

## MR07-001

The L1 skill for device selection involves enabling the projector (c) and shared whiteboard link (f) when breakout groups are required, the video conferencing terminal (d) when remote attendees are present and training is active, and the door occupancy sign (b) for large meetings. Main lighting (a) is always enabled. These patterns are derived from observed cases where these devices were consistently added for specific attribute combinations, though task_success remained false in all instances, indicating potential discrepancies in the policy or additional unobserved factors.

## MR07-002

The video conferencing terminal (d) is enabled when remote_attendees is true, regardless of training. The projector (c) and lectern amplification (e) are enabled when a presentation is planned, though e may sometimes be enabled without a presentation. Main lighting (a), door occupancy sign (b), and decorative lights (y) are always enabled. The shared whiteboard link (f) is not consistently required, as evidenced by cases where it was not enabled despite being claimed as always necessary. The policy requires d for remote attendees, c and e for presentations, and a/b/y as defaults, with f being an exception in some scenarios.

## MR07-003

In MR07-003, enabling device 'e' (Lectern amplification) yielded a reward of 0, indicating it was unnecessary for the task. The initial setup included 'a' (Main lighting), 'b' (Door occupancy sign), and 'c' (Projector), which are likely always required. The final on-list added 'f' (Shared whiteboard link) after a 'ready' call, but the task failed (task_success: false). This suggests that while 'f' may be required for breakout groups (as indicated by the request), other devices or conditions were missing. The case highlights that devices like 'e' should be avoided unless explicitly needed, and that even with 'f' enabled, the setup may still lack critical components for success. Evidence from step/4 (action_id) and case R01 (outcome) supports this pattern.

## MR07-004

The L1 skill involves enabling the shared whiteboard link (device f) when breakout groups are present, and the video conferencing terminal (device d) for presentations or remote attendees. The door occupancy sign (device b) and main lighting (device a) are always enabled. Projector (device c) and lectern amplification (device e) depend on presentation needs and group size, while decorative lights (device y) activate for large groups with remote attendees. Training and remote attendance remain primary drivers, but counterexamples show device f can be enabled without training and device d without remote attendees, indicating conditions are not strictly tied to single attributes. The exact rules for f and d remain uncertain due to conflicting evidence.

## MR07-005

The immediate reward is 0 when enabling a device not required by the current attributes. The skill's policy dictates that devices like 'x' (Background music) are not automatically required unless specified by attributes such as remote_attendees or training. In both failed cases, enabling 'x' without these conditions led to a reward of 0, confirming that attribute-driven selection overrides standard setup assumptions. The reward depends on whether the device aligns with the explicitly stated attributes, not on default configurations.

## MR07-006

Enabling 'Decorative lights' (device 'y') does not guarantee a reward of 1 in training sessions with remote attendees. The reward depends on whether 'y' is explicitly required by the room setup policy, which varies based on attributes like breakout groups, presentation, and group size. In the observed cases, 'y' was enabled despite the policy not mandating it, resulting in a reward of 0. The skill highlights that 'y' is not a universal requirement and its inclusion depends on specific combinations of attributes, making its activation alone insufficient for task success.

## MR07-007

The L1 skill involves enabling the main lighting ('a') first, followed by additional devices based on specific attributes: if a presentation is planned, enable the projector ('c') or video conferencing terminal ('d'); if remote attendees are present, enable the video conferencing terminal ('d'); for training sessions, enable the lectern amplification ('e'); if breakout groups are formed, enable the shared whiteboard link ('f'); and for large groups, enable the door occupancy sign ('b') or background music ('x'). This ensures all required devices are activated according to the room's setup policy, with 'a' always being the first device enabled.

## MR07-008

The device 'b' (Door occupancy sign) is required when remote_attendees is true. This is evidenced by multiple successful outcomes where enabling 'b' was part of the required devices when remote attendees were present, aligning with the need to manage room occupancy for virtual participants. Cases where 'b' was enabled alongside remote_attendees, regardless of other attributes, showed higher success rates, indicating a direct correlation between remote attendance and the necessity of the door occupancy sign.

## MR07-009

The L1 skill for this bucket is to enable the projector (device 'c') exclusively when a presentation is planned. Across all cases, device 'c' was enabled with reward 1 only when 'presentation' was true, irrespective of other attributes like remote attendees, training, or breakout groups. The counterexamples (presentation=false with reward 0) confirm this rule, as incorrect enablements of 'c' in those cases aligned with the 0 reward, reinforcing that 'presentation' is the sole determining factor. No other attributes influenced the requirement for 'c', and all successful enablements occurred when 'presentation' was true.

## MR07-010

The L1 skill for this bucket involves enabling the Video conferencing terminal (device 'd') whenever remote_attendees is true, as evidenced by its consistent inclusion in successful on-lists across multiple cases. This device is required in all scenarios with remote participants, regardless of other attributes like presentation or breakout groups. Additional devices such as Main lighting ('a') and Lectern amplification ('e') are often enabled in conjunction with 'd', particularly when there is a presentation. However, the core pattern is that 'd' is always necessary for remote_attendees, and its activation is rewarded with a 1-point reward in each case where it is part of the correct final configuration.

## MR07-011

The L1 skill for this bucket is to enable the 'e' (Lectern amplification) device whenever there is a presentation, remote attendees, or a training session. This decision is based on observed patterns in historical cases where 'e' was successfully enabled in scenarios involving a presentation (e.g., R02, R06, R07, R08, R13, R18), remote attendees (e.g., R02, R05, R07, R08, R13, R17), or training sessions (e.g., R03, R05, R08, R11, R13, R18). The device is consistently enabled in these contexts, aligning with the need for amplification in meetings with remote participation, presentations, or training sessions. However, it is not required in all cases with these attributes, indicating that additional factors (e.g., breakout groups, group size) may influence its necessity, but the primary trigger appears to be the presence of a presentation, remote attendees, or training sessions.

## MR07-012

The Shared whiteboard link (device f) is required **exclusively** when breakout groups are planned (breakout_groups=true). This device is consistently enabled in all scenarios where attendees split into smaller groups, regardless of group size, remote participation, or training status. The counterexample confirms that enabling device f when breakout_groups=false results in a zero reward, proving the condition is strictly tied to breakout group planning. No other factors influence its requirement, and it is never needed otherwise.
