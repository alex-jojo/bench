# L1 Skill Library

## MR01-001

The required devices depend on the attributes: 'b' (Door occupancy sign) is always enabled. For remote attendees, 'd' (Video conferencing terminal) is enabled. During training sessions, 'e' (Lectern amplification), 'f' (Shared whiteboard link), and 'y' (Decorative lights) are required. 'c' (Projector) is enabled if a presentation is planned. However, in observed cases, enabling 'c' did not lead to success, suggesting it may not be required unless a presentation is planned.

## MR01-002

The L1 skill involves selecting devices based on specific attributes: 'd' (Video conferencing terminal) is required for presentations or breakout groups, 'c' (Projector) for presentations, 'e' (Lectern amplification) for training sessions, 'f' (Shared whiteboard link) for breakout groups, and 'a' (Main lighting) and 'y' (Background music) for large groups. 'b' (Door occupancy sign) is enabled in some cases but not consistently tied to a specific attribute. Devices are enabled one at a time, with feedback indicating success or failure based on the final on-list matching required devices. The fixed setup policy ensures devices are activated according to these patterns, with rewards reflecting correct or incorrect selections.

## MR01-003

The L1 skill for this bucket involves enabling devices based on specific attributes, with some devices always required and others conditional on up to two factors. In the observed case (MR01-003), the request indicated a small group, in-person attendance, no training, no presentation, and breakout groups. The enabled devices 'e' (Lectern amplification) and 'f' (Shared whiteboard link) were part of the on-list, but the final setup included 'a' (Main lighting), 'b' (Door occupancy sign), 'd' (Video conferencing terminal), 'e', and 'f'. However, the task failed, indicating that additional devices like 'c' (Projector) or 'x' (Background music) might have been required. The reward for enabling 'e' was 0, suggesting it was not a required device for this configuration. This highlights that while some devices (e.g., 'd') may be consistently required regardless of attributes, others depend on specific conditions, and missing critical devices leads to task failure.

## MR01-004

The L1 skill involves enabling the shared whiteboard link (device 'f') when a presentation is planned, as observed in cases where 'presentation' was true. However, this action alone does not guarantee task success, as evidenced by failed outcomes in all three cases. The shared whiteboard is consistently enabled across scenarios with presentations, but additional devices (e.g., projector, video conferencing terminal) are likely required depending on attributes like training, remote attendance, or group size. The policy indicates that device requirements are context-dependent, with 'f' being part of the solution when a presentation is planned, though other factors (e.g., breakout groups, remote attendees) may influence the full set of required devices.

## MR01-005

The L1 skill involves enabling devices based on specific attributes: main lighting (a) and door occupancy sign (b) are always required. Projector (c) and lectern amplification (e) are needed for presentations. Video conferencing terminal (d) activates with remote attendees. Shared whiteboard link (f) is required for breakout groups. Background music (x) is consistently enabled across all cases but lacks explicit conditional triggers in the observed patterns. Devices are enabled sequentially, with the final ready action confirming the complete set, though task success is not guaranteed by the final on-list alone.

## MR01-006

The Decorative lights (y) are not required in any of the scenarios, as enabling them in all cases led to task failure, indicating they are not part of the necessary devices for the booking. This suggests that 'y' should never be enabled, as its inclusion in the on-list consistently resulted in unsuccessful task completion across all four cases, regardless of the meeting attributes.

## MR01-007

The L1 skill for this bucket involves enabling the main lighting (a) always. The video conferencing terminal (d) is required when remote attendees are present. The projector (c) and lectern amplification (e) are needed for presentations. The shared whiteboard link (f) is required for breakout groups, while the door occupancy sign (b) is needed for training sessions. These patterns align with the observed cases where devices are enabled based on specific attributes like group size, remote participation, training status, and session structure.

## MR01-008

The Door occupancy sign (device 'b') is always required and must be enabled in every booking, regardless of other attributes. This is evidenced by its consistent activation in all 19 cases, with a reward of 1 for each successful enable_device call. While other devices vary based on attributes like group size, remote attendance, or breakout groups, device 'b' is universally mandated by the fixed setup policy, ensuring its inclusion in every room preparation sequence.

## MR01-009

The Projector (device 'c') is required whenever a presentation is planned. This is evidenced by multiple successful cases where enabling 'c' was rewarded (reward 1) and was part of the final on-list for task success. Across all cases, 'c' was consistently enabled when 'presentation' was true, regardless of other factors like remote attendees or breakout groups. The projector's necessity aligns with its role in displaying presentations, making it a conditional requirement tied directly to the 'presentation' attribute.

## MR01-010

The Video conferencing terminal (device 'd') is required whenever remote_attendees is true, as evidenced by 11 out of 11 cases where this condition was met. This device is consistently enabled in scenarios involving remote participation, regardless of other factors like training sessions, presentations, or breakout groups. No other device shows a similar universal dependency on remote_attendees, making 'd' the critical device for enabling remote access in all observed cases.

## MR01-011

Device 'e' (Lectern amplification) is required whenever a presentation is planned (presentation is true). Additionally, if there are remote attendees (remote_attendees is true), the Video conferencing terminal (device 'd') should be enabled. Training sessions (training is true) may also require device 'e', but the primary trigger is the presence of a presentation. Breakout groups (breakout_groups is true) do not directly influence device 'e' but may require additional devices like the Shared whiteboard link (device 'f') or Decorative lights (device 'y') depending on the context. Large meetings (large_meeting is true) often necessitate device 'd' for remote participation, while small groups may rely on device 'e' for amplified audio during presentations. The fixed setup policy ensures device 'e' is consistently enabled for all scenarios involving a presentation, regardless of other attributes.

## MR01-012

The Shared whiteboard link (device 'f') is required for all training sessions, regardless of presentation or breakout groups, as evidenced by cases R01 and R14 where training was true and 'f' was enabled with reward 1. However, additional devices like 'c' (Projector) and 'd' (Video conferencing terminal) are conditionally required for presentations and remote attendees, as seen in R01 (small group with remote attendees, presentation, and breakout groups). Large meetings without training (R07) also require 'c', 'd', and 'e' (Lectern amplification), while cases without training (R17) may include 'a' (Main lighting) and 'x' (Background music) for ambiance. Breakout groups may necessitate 'f' for collaborative tools, but its necessity is tied to training rather than group size alone.
