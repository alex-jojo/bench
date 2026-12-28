# L1 Skill Library

## MR06-001

The L1 skill determines required devices based on booking attributes. For training sessions (training=True), the projector (c) is always required. Remote attendees (remote_attendees=True) necessitate the video conferencing terminal (d). Breakout groups (breakout_groups=True) or large meetings (large_meeting=True) require the shared whiteboard link (f). Decorative lights (y) are only required for remote sessions. Other devices like main lighting (a), door sign (b), and background music (x) are conditionally enabled based on meeting type, but only if explicitly required by the skill's rules. The policy ensures devices are enabled according to attribute combinations, with no device required beyond these conditions.

## MR06-002

The required devices depend on meeting attributes. Breakout_groups (true) always requires video conferencing terminal (d). Presentation (true) requires projector (c). Training (true) requires shared whiteboard link (f) and lectern amplification (e). Large_meeting (true) necessitates projector (c). Background music (x) is added for breakout_groups, and decorative lights (y) are included for training sessions. Video conferencing terminal (d) is enabled when breakout_groups is true or remote_attendees is true. Main lighting (a) and door occupancy sign (b) are not explicitly tied to attributes and remain unknown. The policy must account for remote_attendees as a condition for d, as evidenced by counterexamples where d was enabled when breakout_groups was false but remote_attendees was true.

## MR06-003

The required devices are determined by the attributes: if a presentation is planned, projector (c), whiteboard (f), and lectern amplification (e) are required. If remote attendees are present or breakout groups are needed, video conferencing terminal (d) is required. For large meetings, background music (x) is added. Main lighting (a) is always required. Door occupancy sign (b) is not required unless specified. Lectern amplification (e) is also required if a training session is planned, regardless of presentation. This adjustment addresses counterexamples where 'e' was enabled without a presentation in training contexts, aligning with observed rewards and feedback. Devices are enabled based on these conditions, with the final on-list confirmed via the 'ready()' action.

## MR06-004

The required devices are determined by the attributes: 'a' (Main lighting) is always on. 'f' (Shared whiteboard link) is required when presentation is true or training is true. 'd' (Video conferencing terminal) is required when remote_attendees is true or training is true. 'c' (Projector) and 'e' (Lectern amplification) are required when presentation is true. 'b' (Door occupancy sign) is required when large_meeting is true or remote_attendees is true. These conditions ensure all necessary devices are enabled for the booking's specific attributes. Counterexamples indicate that 'f' may also be required in cases where training is true, even if presentation is not planned. 'b' is required when either large_meeting or remote_attendees is true, as per the policy.

## MR06-005

The required devices for a booking depend on the attributes: training sessions require a projector (c) and video conferencing terminal (d) for remote attendees, while large meetings may need additional devices like shared whiteboard link (f). Background music (x) is added in cases with remote attendees or training sessions. The fixed setup policy ensures devices like main lighting (a) and door occupancy sign (b) are always enabled. Breakout groups (true) require whiteboard link (f) for each group, but this is not always necessary. The final on-list must include exactly the required devices, with x added in scenarios involving remote attendance or training, and other devices based on meeting size and type.

## MR06-006

reward prediction for device 'y' (background music) should be 0 when remote_attendees or training is false, as per historical records where y was inconsistently enabled across cases with varying attributes. The error stems from prior validation incorrectly assigning reward 1 to y in scenarios where its activation wasn't required by the policy. The corrected rule ensures y is only enabled when remote_attendees or training is true, aligning with the catalog's fixed setup policy. This adjustment resolves the three contradictions in the previous validation, where y was enabled in cases where those attributes were false, leading to invalid reward predictions. The final JSON reflects this revised logic, ensuring accurate reward assignment based on attribute dependencies.

## MR06-007

The required devices are determined by the attributes of the booking. Main lighting (a) is always enabled. Projector (c) and lectern amplification (e) are required if a presentation is planned. Video conferencing terminal (d) is needed if remote attendees are present. Shared whiteboard link (f) is required for training sessions. Breakout groups (if true) may require additional devices, but the primary requirement is to enable a, c, d, e, and f based on the attributes. Main lighting (a) is always required, while other devices are conditional on the booking's specific attributes.

## MR06-008

The required devices are 'b' (Door occupancy sign), 'c' (Projector), 'd' (Video conferencing terminal), 'e' (Lectern amplification), and 'f' (Shared whiteboard link). 'b' is always required for any meeting. 'c' is needed for presentations, 'd' for remote attendees, 'e' for presentations, and 'f' for training sessions. 'a' (Main lighting) is also required in all cases, though it is not explicitly tied to attributes in the policy. The device 'y' (Decorative lights) is optional and not included in successful outcomes, indicating it is not required for the task.

## MR06-009

The projector ('c') is required only when a presentation is planned. Other devices are enabled based on specific attributes: 'd' (Video Conferencing Terminal) for remote attendees, 'f' (Shared Whiteboard Link) for training or breakout groups, 'a' (Main Lighting) for large meetings, and 'b' (Door Occupancy Sign) for in-person events. The counterexamples show that the projector is not required when no presentation is planned, invalidating the previous claim of universal requirement. The policy emphasizes that device enablements depend on explicit attributes, not inferred needs. The skill now correctly aligns with the evidence, conditional on the 'presentation' attribute and other explicit factors.

## MR06-010

The video conferencing terminal (d) is required when remote_attendees is true. The projector (c) is required when presentation is true. The door occupancy sign (b) is required when large_meeting is true. The main lighting (a) is required when training is true. The lectern amplification (e) is required when presentation is true. The shared whiteboard link (f) is required when training is true. Background music (x) and decorative lights (y) are not consistently required but may be added in certain contexts based on the organizer's preferences.

## MR06-011

The device 'e' (Lectern amplification) is required when (presentation is true and training is true) or breakout_groups is true. It is also needed when remote_attendees is true, particularly in hybrid settings with presentation or training. However, 'e' is not required for small groups (large_meeting = false) without a presentation or training session. The device is always enabled in training sessions with a presentation, regardless of group size or remote participation. The skill's rule is consistent with 9 in_bucket cases and 2 counterexamples, but the cross_feedback indicates potential inconsistencies in breakout_groups scenarios. The rule is validated when (presentation ∧ training) ∨ breakout_groups, with exceptions for small groups without presentation/training.

## MR06-012

The Shared whiteboard link (f) is required when breakout_groups is true, as it is consistently enabled in all cases where attendees split into smaller groups. Additionally, other devices like the projector (c) are required for training sessions with presentations, and the door occupancy sign (b) or lectern amplification (e) may be needed based on remote_attendees and training attributes. The fixed policy ensures 'f' is always enabled in breakout scenarios, while other devices are determined by the specific combination of attributes.
