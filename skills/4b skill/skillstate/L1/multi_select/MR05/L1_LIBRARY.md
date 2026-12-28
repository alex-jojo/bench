# L1 Skill Library

## MR05-001

The projector (device 'c') is required when breakout_groups is true, as evidenced by three cases where this condition was met. In all instances, enabling 'c' was part of the final on-list, regardless of whether the meeting was a training session or regular meeting. This pattern holds across scenarios with varying remote_attendees and presentation status, indicating that breakout_groups is the primary attribute dictating the need for the projector. Other devices (e.g., 'a', 'b', 'e') are consistently enabled in these cases, but the projector's inclusion is directly tied to the breakout_groups attribute.

## MR05-002

The required devices depend on the meeting attributes: video conferencing terminal (d) is needed for breakout groups, projector (c) and whiteboard link (f) for training sessions with presentations, and door occupancy sign (b) and background music (x) for large meetings. Main lighting (a) is included in both cases, possibly for general use. These selections align with historical outcomes where breakout groups and training sessions triggered specific device enablements, though policy may vary from common expectations.

## MR05-003

The required devices depend on the booking attributes. Lighting (a) is always enabled. For breakout groups, the projector (c) and lectern amplification (e) are required. A presentation necessitates the projector (c) and shared whiteboard (f). Remote attendees require the video conferencing terminal (d). Large meetings add the video conferencing terminal (d) and shared whiteboard (f). Breakout groups in small meetings require only the projector (c) and amplification (e), while large meetings with presentations require all five devices (c, d, e, f) plus lighting (a). The fixed setup policy ensures lighting is always on, but other devices are conditionally enabled based on the attributes.

## MR05-004

The required devices for a training session with a presentation and breakout groups include the projector (c), lectern amplification (e), and shared whiteboard link (f). Main lighting (a) and door occupancy sign (b) are always enabled. A video conferencing terminal (d) is required if remote_attendees is true. Background music (x) and decorative lights (y) are optional and not consistently required across cases. The shared whiteboard link (f) is universally required for training sessions, while other devices depend on specific attributes like large_meeting or remote_attendees.

## MR05-005

The required devices are determined by the attributes: projector (c) and whiteboard (f) when training or presentation is true, video conferencing terminal (d) when remote_attendees is true, main lighting (a) when large_meeting is true, background music (x) when breakout_groups is true, and door occupancy sign (b) is always required. These are enabled based on the observed cases where devices were added in scenarios matching the attributes, ensuring all necessary equipment is activated for the booking's specific needs.

## MR05-006

The required devices for a training session with a presentation and breakout groups in a small in-person group include the projector (c), lectern amplification (e), shared whiteboard link (f), and background music (y). These are determined by the attributes: training is true, presentation is true, breakout groups is true, and the group is small. The video conferencing terminal (d) is not required as remote attendees are false. The background music (y) is included in the final on-list for R11, indicating it is required in this context despite the 0 reward for enabling it, as the first valid call for a required device earns a reward, and this case's feedback aligns with the successful final on-list. Other devices like main lighting (a) and decorative lights (x) are not explicitly required by the attributes but may be included based on historical patterns. The decision is based on the provided facts and reference material, ensuring all required devices are enabled before confirming the room is ready.

## MR05-007

The required devices for the booking are 'a' (Main lighting) always, plus 'c' (Projector) if a presentation is planned, 'd' (Video Conferencing Terminal) if remote attendees are present, 'e' (Lectern Amplification) if it's a training session, and 'f' (Shared Whiteboard Link) if breakout groups are required. These devices are enabled based on the attributes specified in the request.

## MR05-008

The required devices are determined by the booking attributes. Device 'b' (Door occupancy sign) is always enabled. For presentations, enable 'c' (Projector) in regular meetings and 'e' (Lectern amplification) in training sessions. Remote attendees require 'd' (Video conferencing terminal). Training sessions also require 'e'. Large meetings may need additional devices like 'f' (Shared whiteboard link) or 'x' (Background music). Breakout groups may require 'd' or other devices based on the context. Always enable 'b' and adjust other devices according to the specific attributes of the request.

## MR05-009

The Projector (c) is required when a presentation is planned (presentation is true) and either a training session is occurring (training is true) or the group is described as large (large_meeting is true). It is also required when breakout groups are present (breakout_groups is true) and a presentation is planned. The Video Conferencing Terminal (d) is required only when remote attendees are present (remote_attendees is true). The Lectern Amplification (e) is required when a presentation is planned and the group is large (large_meeting is true). The Shared Whiteboard Link (f) is required when a presentation is planned and the group is large (large_meeting is true). The Background Music (x) is required when the group is small (large_meeting is false) and remote attendees are present (remote_attendees is true).

## MR05-010

The required devices are determined by the attributes of the booking. Video conferencing terminal (d) is needed when remote_attendees or training is true. Projector (c) is required for a presentation. Lectern amplification (e) is needed for training sessions. Main lighting (a) and door occupancy sign (b) are required for large meetings. Shared whiteboard link (f) and decorative lights (y) are needed when breakout groups are present. These devices are enabled based on the specific combination of attributes in the request, ensuring all necessary equipment is activated for the meeting type and size.

## MR05-011

The required devices are main lighting (a), door sign (b), and lectern amplification (e) for all training sessions with a presentation. If remote attendees are present, video conferencing terminal (d) is required. If breakout groups are involved and remote attendees are present, projector (c) is also needed. These devices are enabled based on the presence of a presentation, remote attendees, and breakout groups in the booking request.

## MR05-012

The Shared whiteboard link (f) is required when a training session is planned (training is true) or when attendees will split into breakout groups (breakout_groups is true). Additionally, other devices are required based on the presence of a presentation, remote attendees, and group size. For example, a projector (c) is needed for presentations, video conferencing (d) for remote attendees, and lighting (a/y) for general use. The device is always enabled in training scenarios and when breakout groups are required, regardless of other attributes.
