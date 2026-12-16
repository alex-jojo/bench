# L1 Skill Library

## MR08-001

Enable the projector (device 'c') when the session is a training session (training is true), as this is required for training regardless of other attributes. The projector is consistently enabled in all training-related cases, even when other attributes like remote attendance or breakout groups vary, indicating its necessity for training sessions irrespective of additional factors.

## MR08-002

The L1 skill involves enabling devices based on specific attributes: the video conferencing terminal (d) and shared whiteboard (f) are required for breakout groups, the projector (c) is needed for presentations, and background music (x) is enabled when breakout groups are present but not for presentations. The main lighting (a) and door occupancy sign (b) are always required, while lectern amplification (e) is enabled in both cases. The presence of breakout groups consistently triggers d and f, with additional devices like c or x depending on other attributes like presentations or unspecified conditions.

## MR08-003

In scenarios where breakout_groups is true and remote_attendees is false, the lectern amplification (device 'e') is not required, as evidenced by the failed task in case MR08-003 where enabling 'e' resulted in a reward of 0. Conversely, the video conferencing terminal (device 'd') is consistently enabled in initial setups for small in-person meetings without training, regardless of remote_attendees status. This aligns with the policy that 'd' is always required for meetings involving breakout groups, as seen in the initial state of case R11 where 'd' was already on before any actions. The failure to include 'e' in the final on-list (task_success: false) confirms its unnecessary inclusion, highlighting that devices depend on specific attributes like breakout_groups rather than direct correlations with meeting size or in-person attendance.

## MR08-004

The L1 skill identifies device requirements based on attribute combinations. Video conferencing (d) is enabled when remote_attendees is true (R07) or training is true (R17). Shared whiteboard link (f) is consistently enabled across both cases, suggesting it is required for all meetings. Decorative lights (y) are added only in R17 (training session), indicating training may require additional ambiance. Projector (c) and lectern amplification (e) are enabled in both cases, possibly due to general meeting needs. The fixed setup policy ensures all devices are evaluated against at most two attributes, with no single attribute dictating device necessity.

## MR08-005

In the observed cases, enabling device 'x' (Background music) was consistently added during the booking process but was not required for task success. Across all scenarios, 'x' was enabled despite varying conditions (e.g., large/small groups, remote attendance, training, breakout groups), yet the final on-list did not align with the required devices, resulting in task failure. This suggests 'x' is not a required device under the fixed setup policy. Required devices instead depend on attributes like presentation (e.g., 'c' for projector), remote attendees (e.g., 'd' for video conferencing), and training (e.g., 'f' for shared whiteboard), but 'x' was erroneously enabled in all cases, indicating a need to avoid its activation unless explicitly required by the policy.

## MR08-006

Enable decorative lights (y) in all scenarios, as evidenced by their consistent activation across all cases regardless of specific attributes like presentation, remote attendees, or training sessions. This suggests a universal requirement for decorative lighting, though task success was not achieved in any case, indicating potential discrepancies in device selection.

## MR08-007

The L1 skill for this bucket is to always enable the Main lighting (device 'a') as the first required device. Additional devices are enabled based on specific attributes: the Video conferencing terminal ('d') is required when remote attendees are present, the Projector ('c') for presentations, the Lectern amplification ('e') for training sessions without presentations, and the Shared whiteboard link ('f') for breakout groups. These dependencies are determined by the task's attributes, ensuring devices are enabled according to the fixed setup policy.

## MR08-008

Enable device 'b' (Door occupancy sign) when remote_attendees is true, as this is the consistent pattern across historical cases where enabling 'b' was rewarded. Device 'b' is required in scenarios with remote participants, regardless of other attributes like training or breakout groups, based on 14 out of 19 cases showing this correlation.

## MR08-009

The L1 skill for this bucket is to enable the projector (device 'c') when a presentation is planned. Across all cases, device 'c' was consistently enabled in scenarios where the request explicitly mentioned a presentation, regardless of other attributes like group size, remote attendance, or training status. This aligns with the policy that devices are required based on at most two attributes, and the projector's activation is directly tied to the presence of a presentation. Cases where the task succeeded or failed often included 'c' when a presentation was planned, indicating its necessity for visual content delivery. Other devices (e.g., video conferencing, whiteboard) were conditionally enabled based on additional factors like remote attendance or breakout groups, but the projector's requirement was uniformly linked to the presentation attribute.

## MR08-010

The video conferencing terminal (device 'd') is required whenever there are remote attendees (remote_attendees is true), and in training sessions with a presentation, it is also required. However, the primary condition is the presence of remote attendees, which consistently triggers the need for device 'd' across all cases where it was enabled and the task succeeded.

## MR08-011

Enable the lectern amplification (e) for all training sessions, as it is consistently required across all cases where training is true, regardless of other factors like presentation or breakout groups. This device is essential for ensuring clear audio during training sessions, especially when remote attendees are involved or when breakout groups are present.

## MR08-012

The Shared whiteboard link (device 'f') is required whenever breakout groups are planned, as evidenced by all successful and rewarded enable_device calls for 'f' occurring in cases where breakout_groups was true. This pattern holds across varying conditions like training, remote attendance, and meeting size, indicating that breakout_groups directly necessitates 'f'. Other devices may vary based on additional factors, but 'f' is consistently enabled when breakout groups are present, aligning with the observed reward structure and task outcomes.
