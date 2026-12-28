# L1 Skill Library

## MR01-001

Enable the video conferencing terminal (d) when remote_attendees is true or training is true. Enable the projector (c) if breakout_groups is true. Enable the shared whiteboard link (f) when training is true or breakout_groups is true. Enable main lighting (a) and decorative lights (y) if large_meeting is true. Enable door occupancy sign (b) and lectern amplification (e) for in-person meetings. Verify all required devices are enabled before calling ready().

## MR01-002

The required devices are determined by the attributes: a (Main lighting) and b (Door occupancy sign) are always enabled. For training sessions, enable c (Projector) and d (Video conferencing terminal). If a presentation is planned, enable e (Lectern amplification). Large meetings require c and d. Breakout groups necessitate x (Background music) if the meeting is large. Video conferencing (d) is also required for breakout groups. Devices are enabled based on these conditions, with the final on-list containing exactly the required devices as per the venue's fixed setup policy.

## MR01-003

The action of enabling device 'e' (Lectern amplification) in the case MR01-003 resulted in a reward of 0, indicating it may not be required based on the policy. The initial request specified a small group, in-person attendance, no training, no presentation, and breakout groups. Historical records show that 'f' (Shared whiteboard link) was enabled first, but the final on-list included additional devices like 'a', 'b', 'd', which may have been unnecessary for a small, in-person meeting without training. The task failed because the final on-list did not match the required devices for the scenario, despite 'e' being part of the enabled devices. The policy emphasizes that device names do not always indicate necessity, and the correct devices should be determined by the attributes (breakout_groups: true, training: false).

## MR01-004

The required devices depend on the booking attributes. For training sessions (training = true), enable the video conferencing terminal (d) if remote_attendees (true) or presentation (true). Large meetings (large_meeting = true) require the projector (c) and shared whiteboard link (f). Breakout groups (breakout_groups = true) necessitate the shared whiteboard link (f). Presentations (presentation = true) demand the projector (c) and lectern amplification (e). Large meetings with presentations and remote attendees or breakout groups may require additional lighting (a) and decorative lights (y). However, the policy is ambiguous for non-training sessions regarding remote_attendees and video conferencing terminals (d), leading to uncertain cases. The skill’s rules apply strictly to training sessions, but historical examples show contradictions, leaving some device requirements unconfirmed.

## MR01-005

The required devices depend on the combination of attributes: presentation (true) necessitates projector (c), video conferencing (d), and lectern amplification (e); breakout groups (true) require shared whiteboard link (f); large meetings (true) demand main lighting (a) and door occupancy sign (b); remote attendees (true) need video conferencing (d); and training sessions (true) include background music (x). Background music (x) is also enabled in cases with breakout groups. All devices are permanently enabled once activated, and the final on-list must match the task's required devices for success.

## MR01-006

The device 'y' (Background music) is enabled in all cases where the room status is 'open' and the device is not already on. This pattern holds across four distinct scenarios, regardless of specific attributes like group size, remote attendance, or training type. While the policy does not explicitly link 'y' to any single attribute, its consistent inclusion in all 'open' states suggests it is always required when the room is unoccupied and the task requires device activation. The reward for enabling 'y' is 0, but process points vary, indicating it is a necessary but not strictly conditional device based on the observed records.

## MR01-007

The required devices for the booking are determined by the five attributes: presentation, remote_attendees, training, large_meeting, and breakout_groups. Main lighting (a) is always required. If a presentation is planned, projector (c) and lectern amplification (e) are needed. For remote attendees, video conferencing terminal (d) is essential. Training sessions require projector (c) and lectern amplification (e). Large meetings necessitate video conferencing terminal (d) and shared whiteboard link (f). Breakout groups require shared whiteboard link (f). Additional devices like decorative lights (y) may be included based on specific scenarios. The final on-list must include exactly these devices to confirm the room is ready, with all devices enabled once and no extras.

## MR01-008

The Door occupancy sign (device 'b') is always required for all booking scenarios. Additional devices are enabled based on the presence of a presentation (true) or remote attendees (true), with training sessions requiring the projector (device 'c') and video conferencing terminal (device 'd') for remote participation. Large meetings necessitate the shared whiteboard link (device 'f'), while breakout groups require the lectern amplification (device 'e') and background music (device 'x') for acoustic support. The main lighting (device 'a') is universally required to ensure adequate illumination. The decision to enable device 'b' is consistent across all cases, indicating its necessity regardless of specific attributes.

## MR01-009

The projector (c) is required if and only if both training and presentation are true. This is confirmed by 6 cases where enabling 'c' was necessary when training and presentation were true, and 5 cases where training was false (e.g., regular meetings) contradict the claim. Cross-feedback clarifies that the projector is only required when both training and presentation are true, as evidenced by a counterexample where training was true but presentation was false, leading to a zero reward for enabling 'c'.

## MR01-010

The required devices for the booking are determined by the attributes: video conferencing terminal (d) is always needed for remote attendees. Projector (c) and lectern amplification (e) are required for presentations. Shared whiteboard link (f) is needed for breakout groups. Main lighting (a) and door occupancy sign (b) are general requirements. If breakout groups are not required, f is omitted. Training sessions necessitate c and e, while large meetings may require additional devices, but historical data shows a, b, c, d, e, f as the standard set for training with remote attendees and breakout groups.

## MR01-011

The required device is 'e' (Lectern amplification) when a presentation is explicitly planned. This is validated by 10 consistent cases where 'e' was enabled with a reward in scenarios with a presentation, and 8 contradicted cases where 'e' was enabled without a presentation (resulting in 0 rewards). The counterexample confirms 'e' is strictly required only when 'presentation' is true. Other devices (e.g., 'a', 'c', 'd') are context-dependent but 'e' is universally tied to 'presentation' in training sessions. The rule applies regardless of other attributes like breakout groups or remote attendees, but must strictly exclude scenarios without a presentation.

## MR01-012

The required devices for a booking are determined by the attributes: training, presentation, breakout_groups, and remote_attendees. When training is true, the shared whiteboard link (f) is required. Presentation (true) necessitates the projector (c), video conferencing terminal (d), and lectern amplification (e). Breakout_groups (true) and remote_attendees (true) require the video conferencing terminal (d) and shared whiteboard link (f). Main lighting (a) and door occupancy sign (b) are always required. The shared whiteboard link (f) is added in cases with training and presentation, but its inclusion may lead to failure if not aligned with the final check. The final on-list must include a, b, c, d, e, f for successful task completion.
