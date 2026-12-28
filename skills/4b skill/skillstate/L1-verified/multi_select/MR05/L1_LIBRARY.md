# L1 Skill Library

## MR05-001

The projector (device 'c') is required when either breakout_groups is true or presentation is true. This is confirmed by counterexamples where 'c' was enabled when presentation was true and breakout_groups was false, demonstrating that both attributes independently influence the requirement. The reward for enabling 'c' in these scenarios aligns with the observed outcomes, validating the rule that 'c' is required if either condition is met.

## MR05-002

The required devices depend on remote_attendees and training sessions, not breakout groups. Video conferencing terminal (d) is needed for remote_attendees, projector (c) and whiteboard link (f) for training sessions with presentations, and door occupancy sign (b) and background music (x) for large meetings. Main lighting (a) is always on. This aligns with counterexamples where d was enabled for remote_attendees without breakout groups, and f was enabled in non-training cases. The initial claim about breakout groups was incorrect, as policy prioritizes remote_attendees and training attributes over breakout_groups.

## MR05-003

The required devices depend on the booking attributes. Lighting (a) is always enabled. For breakout groups, the projector (c) and lectern amplification (e) are required. A presentation necessitates the projector (c) and shared whiteboard (f). Remote attendees require the video conferencing terminal (d). Large meetings add the video conferencing terminal (d) and shared whiteboard (f). Breakout groups in small meetings require only the projector (c) and amplification (e), while large meetings with presentations require all five devices (c, d, e, f) plus lighting (a). The fixed setup policy ensures lighting is always on, but other devices are conditionally enabled based on the attributes.

## MR05-004

The required devices for a training session with a presentation and breakout groups include the projector (c), lectern amplification (e), and shared whiteboard link (f). Main lighting (a) and door occupancy sign (b) are always enabled. A video conferencing terminal (d) is required if remote_attendees is true. Background music (x) and decorative lights (y) are optional. The shared whiteboard link (f) is required only when both presentation and breakout_groups are true, not universally for training sessions. This aligns with counterexamples where 'f' was enabled in non-training contexts, invalidating the claim of universal requirement for training sessions.

## MR05-005

The required devices are determined by the attributes: projector (c) and whiteboard (f) when training or presentation is true, video conferencing terminal (d) when remote_attendees is true, main lighting (a) when large_meeting is true, background music (x) when breakout_groups is true, and door occupancy sign (b) is always required. These are enabled based on the observed cases where devices were added in scenarios matching the attributes, ensuring all necessary equipment is activated for the booking's specific needs.

## MR05-006

reward validation error correction for device y in training session with breakout groups and small in-person attendance. The error arises because the system expects a reward of 0 for enabling device y (background music) when it is not explicitly required by the attributes (training: true, presentation: true, breakout groups: true, group: small). The initial reasoning incorrectly assumed y was required, but the policy states that device names do not guarantee necessity. The correct prediction is 0, as y is not explicitly mandated by the provided facts, aligning with the expected outcome. The error highlights the need to strictly adhere to attribute-based requirements rather than assumptions. The reward for enabling y is 0 because it is not a required device in this context. The correction ensures consistency with the policy and historical records, where only explicitly required devices earn rewards. The final on-list must include only devices mandated by the attributes, excluding y in this case. The reward prediction is adjusted to 0, resolving the validation error.

## MR05-007

The required devices for the booking are 'a' (Main lighting) always, plus 'c' (Projector) if a presentation is planned, 'd' (Video Conferencing Terminal) if remote attendees are present, 'e' (Lectern Amplification) if it's a training session, and 'f' (Shared Whiteboard Link) if breakout groups are required. These devices are enabled based on the attributes specified in the request.

## MR05-008

The required devices are determined by the booking attributes. Device 'b' (Door occupancy sign) is always enabled. For presentations, enable 'c' (Projector) in regular meetings and 'e' (Lectern amplification) in training sessions. Remote attendees require 'd' (Video conferencing terminal). Training sessions also require 'e'. Large meetings may need additional devices like 'f' (Shared whiteboard link) or 'x' (Background music). Breakout groups may require 'd' or other devices based on the context. Always enable 'b' and adjust other devices according to the specific attributes of the request.

## MR05-009

The Projector (c) is required when presentation is true and (training is true or large_meeting is true), or when breakout_groups is true and presentation is true. The Video Conferencing Terminal (d) is required only when remote_attendees is true. The Lectern Amplification (e) and Shared Whiteboard Link (f) are required when presentation is true and large_meeting is true. The Background Music (x) is required when large_meeting is false and remote_attendees is true. These conditions align with all observed examples, including counterexamples where incorrect enables received 0 reward, confirming the rules.

## MR05-010

The required devices are determined by the attributes of the booking. Video conferencing terminal (d) is needed when remote_attendees or training is true. Projector (c) is required for a presentation. Lectern amplification (e) is needed for training sessions. Main lighting (a) and door occupancy sign (b) are required for large meetings. Shared whiteboard link (f) and decorative lights (y) are needed when breakout groups are present. These devices are enabled based on the specific combination of attributes in the request, ensuring all necessary equipment is activated for the meeting type and size.

## MR05-011

The required devices are main lighting (a), door sign (b), and lectern amplification (e) only when training is true and presentation is true. Video conferencing terminal (d) is required if remote_attendees is true. Projector (c) is needed if breakout_groups is true and remote_attendees is true. These conditions are evaluated independently, with e only required for training sessions with a presentation. Other devices are added based on remote attendance and breakout groups, but not for non-training scenarios. The skill correctly identifies e as required for training with presentation but fails in non-training cases, as shown in counterexamples.

## MR05-012

The Shared whiteboard link (f) is required when a training session is planned (training is true) or when attendees will split into breakout groups (breakout_groups is true). Additionally, other devices are required based on the presence of a presentation, remote attendees, and group size. For example, a projector (c) is needed for presentations, video conferencing (d) for remote attendees, and lighting (a/y) for general use. The device is always enabled in training scenarios and when breakout groups are required, regardless of other attributes.
