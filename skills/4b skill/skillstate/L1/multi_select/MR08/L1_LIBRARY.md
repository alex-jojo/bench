# L1 Skill Library

## MR08-001

The required devices for a booking are determined by the following conditions: Main lighting (a) and door occupancy sign (b) are always on. Projector (c) is required when training is true or large_meeting is true. Video conferencing terminal (d) is required when remote_attendees is true. Lectern amplification (e) and shared whiteboard link (f) are required when training is true. Background music (x) and decorative lights (y) are required when remote_attendees is true. These devices are enabled based on the attributes provided in the request, ensuring the room is prepared for the specified meeting type and group size.

## MR08-002

The required devices are determined by the attributes: for breakout groups, the video conferencing terminal (d) and background music (x) are enabled. If a presentation is planned, the projector (c) and shared whiteboard link (f) are also required. Main lighting (a), door sign (b), and lectern amplification (e) are always required. These devices are enabled based on the combination of breakout groups and presentation status, with additional devices for large meetings and remote attendees.

## MR08-003

In the case R11, enabling device 'e' (Lectern amplification) was performed but not required, as the attributes indicate no presentation (presentation=false) and no training (training=false). The breakout_groups=true attribute might suggest a need for collaboration tools, but the catalog lacks a direct match. The reward of 0 for enabling 'e' confirms it was unnecessary, while the final 'ready' status with task_success=false indicates the on-list included extra devices (e.g., 'e') not required by the attributes. The correct devices should align with the attributes: small group (no large_meeting), in-person (remote_attendees=false), and breakout_groups=true, which may require a whiteboard link (f) or video conferencing (d) for remote splits, but the case outcome shows 'e' was erroneously enabled, leading to failure.

## MR08-004

The required devices depend on the booking attributes: training (true) necessitates the whiteboard link (f), presentation (true) requires lectern amplification (e), and remote_attendees (true) demands video conferencing (d). Large_meeting (true) may add additional devices like main lighting (a) and door sign (b). Training sessions with presentation also include background music (y) when applicable. For example, in R17 (training, presentation, small group), devices a, b, c, d, e, f, y are enabled, while R07 (large group, remote attendees, no training) requires a, b, c, d, e, f. Breakout_groups (false) and no presentation exclude devices like y.

## MR08-005

The device 'x' (Background music) is consistently enabled across all cases, regardless of the meeting type or group size. However, other devices depend on specific attributes: 'c' (Projector) and 'd' (Video conferencing terminal) are required for presentations or remote attendees, 'f' (Shared whiteboard link) is needed for training sessions with breakout groups, and 'y' (Decorative lights) is added in scenarios with a presentation. 'x' is always enabled, but its necessity is not tied to any single attribute, as evidenced by its inclusion in all cases. Other devices like 'a' (Main lighting) and 'b' (Door occupancy sign) are frequently added but not strictly required by the policy, as their inclusion varies by case.

## MR08-006

The device 'y' (Background music) is enabled in all cases where remote_attendees is true, training is true, or breakout_groups is true. This pattern is observed across four distinct scenarios: (1) a large group with remote attendees and a presentation (R04), (2) a small group with remote attendees and training (R15), (3) a small group with training and a presentation (R17), and (4) a large group with breakout groups (R19). In each case, 'y' is added to the on-list, indicating it is required when any of these conditions are met. The policy does not strictly align with device names, but the evidence shows 'y' is consistently enabled in these contexts.

## MR08-007

The required devices for a booking are determined by the attributes: 'a' (Main lighting) is always enabled. For training sessions, 'd' (Video conferencing terminal) and 'e' (Lectern amplification) are required. If remote attendees are present, 'b' (Door occupancy sign) is added. Breakout groups necessitate 'f' (Shared whiteboard link). Presentation planning requires 'e' (Lectern amplification), and large meetings also require 'e'. These selections are based on historical case outcomes where successful bookings consistently enabled these devices according to the attributes, with 'a' always present and other devices added based on specific scenario requirements.

## MR08-008

The required device for the booking is the 'Door occupancy sign' (b). This device is consistently enabled in all successful cases across different scenarios, including large meetings, remote attendees, training sessions, and breakout groups. While other devices like the projector (c), video conferencing terminal (d), or shared whiteboard link (f) are sometimes added based on specific attributes (e.g., remote_attendees, presentation, breakout_groups), the 'Door occupancy sign' (b) is always required and appears in every successful on-list. This is evidenced by its consistent inclusion in all task_success cases, where it was enabled and remained part of the final on-list. The device's necessity is not explicitly tied to any single attribute but is universally required across all valid booking configurations.

## MR08-009

The required devices are determined by the following attributes: Projector (c) is required for any presentation. Video Conferencing Terminal (d) is required for training sessions or when remote attendees are present. Lectern Amplification (e) is required for presentations. Main Lighting (a) is required for large meetings. Shared Whiteboard Link (f) is required for breakout groups or training sessions. These decisions are based on observed patterns in successful cases where devices were enabled according to the attributes specified in the request.

## MR08-010

The required devices for a booking are determined by the attributes: video conferencing terminal (d) is needed when remote attendees are present or during a training session. Projector (c) and lectern amplification (e) are required for presentations. Shared whiteboard link (f) is essential for breakout groups or large meetings. Other devices like main lighting (a) and door occupancy sign (b) are occasionally included but not strictly required by the attributes. The video conferencing terminal (d) is consistently enabled in training scenarios, even without remote attendees, based on historical success cases. Breakout groups (f) and large meetings (f) are linked to shared whiteboard link (f) inclusion, while presentation (c, e) and remote attendees (d) are primary triggers for their respective devices.

## MR08-011

The device 'e' (Lectern amplification) is required when a presentation is planned and the group is large or remote attendees are present. It is enabled in 10/18 cases where 'presentation' is true and 'large_meeting' or 'remote_attendees' are true. The device is consistently added in scenarios with training sessions and breakout groups, aligning with the policy that 'e' is necessary for amplification during presentations in large or distributed settings.

## MR08-012

The required devices are determined by the attributes: shared whiteboard (f) is always required for breakout groups. Projector (c) is needed for presentations. Video conferencing (d) is required for remote attendees. Main lighting (a) is necessary for large meetings. Lectern amplification (e) is required for presentations or breakout groups. Background music (x) is included for large meetings. These devices are enabled based on the specific attributes of the booking, with f consistently required across successful cases.
