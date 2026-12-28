# L1 Skill Library

## MR04-001

The required devices are determined by the booking attributes. For a large meeting with a presentation and breakout groups, the projector (c) and video conferencing terminal (d) are essential. Lighting (a) and door occupancy sign (b) are always required. In training sessions with remote attendees, video conferencing (d) and projector (c) are needed. Breakout groups necessitate video conferencing (d), while presentations require the projector (c). Devices like shared whiteboard link (f) and decorative lights (y) are context-dependent and not universally required.

## MR04-002

The required devices for a large meeting with a presentation and no training are main lighting (a), door occupancy sign (b), video conferencing terminal (d), lectern amplification (e), and shared whiteboard link (f). If breakout groups are required, add projector (c) and decorative lights (y). Background music (x) is also included for large meetings.

## MR04-003

The required devices are determined by the attributes: if a presentation is planned (true), the projector (d) and lectern amplification (e) are needed. If remote attendees are present (true), the video conferencing terminal (d) is required. Breakout groups (true) necessitate the shared whiteboard link (f). Lighting (a), occupancy sign (b), and decorative lights (y) are always included. In both cases, the on-list after ready includes a, b, d, e, f, y, indicating these devices are consistently required regardless of specific attributes. The first valid enable_device call for a required device earns a reward, but repeated enables or unnecessary devices do not. The final on-list must match exactly to confirm readiness.

## MR04-004

The Shared whiteboard link (f) is required when the booking involves a training session (training = true) or a presentation (presentation = true). In all three cases, 'f' was enabled in scenarios where either training or presentation was true, aligning with the policy that these attributes necessitate the device. For example, in R09 (training = true, presentation = false), 'f' was added; in R10 (training = true, presentation = true), 'f' was enabled; and in R11 (training = false, presentation = true), 'f' was also enabled. The device is not required when both training and presentation are false, as seen in cases where these attributes were not met. This pattern holds across all three cases, confirming the conditional requirement based on the specified attributes.

## MR04-005

For a training session with a presentation and remote attendees, enable the projector (c), video conferencing terminal (d), shared whiteboard link (f), and background music (x). If the group is large, include the main lighting (a) and door occupancy sign (b). For breakout groups, ensure the shared whiteboard link (f) is active. Avoid unnecessary devices like decorative lights (y) unless specified. Verify the final on-list matches the required devices after all steps, using the device catalog and case outcomes to confirm correctness.

## MR04-006

The 'y' device (Background music) is never required based on the provided cases. In all scenarios, enabling 'y' was not part of the successful device setup, as the task failed in every case. The device was added in every case, but the required devices were not fully enabled, indicating 'y' is not a necessary component for any of the described conditions. Therefore, 'y' should always be disabled.

## MR04-007

The required device is always 'a' (Main lighting). Additional devices are enabled based on the attributes: if a presentation is planned, 'c' (Projector) is required; if remote attendees are present, 'd' (Video conferencing terminal) is needed; for large meetings, 'b' (Door occupancy sign) and 'f' (Shared whiteboard link) are required. Breakout groups may necessitate 'f' or other devices depending on the scenario. 'a' is always enabled, while other devices are added according to the specific attributes of the booking.

## MR04-008

The door occupancy sign (b) is required when there are remote attendees or breakout groups. For training sessions with a presentation, the projector (c) and video conferencing terminal (d) are typically needed. In large meetings, main lighting (a) and shared whiteboard link (f) are essential. Breakout groups necessitate the door occupancy sign (b) and shared whiteboard link (f). Remote attendees require the video conferencing terminal (d) and background music (x). The door occupancy sign (b) is consistently enabled in all cases where the action was taken, indicating its necessity for remote participation or group splitting.

## MR04-009

The required devices are determined by the attributes of the booking. The projector (c) is always required when a presentation is planned. The video conferencing terminal (d) is needed when remote attendees are present. The lectern amplification (e) is required for training sessions. The main lighting (a) is needed for large meetings. The shared whiteboard link (f) is required when breakout groups are split. The door occupancy sign (b) is present in some cases but not all. These devices are enabled based on the specific combination of attributes, with the projector (c) consistently required for presentations across all cases.

## MR04-010

The video conferencing terminal (d) is required when remote_attendees is true, as it is consistently enabled in successful cases. Additional devices like the projector (c) and whiteboard link (f) are required for training sessions with presentations, while the lectern amplification (e) is needed for large meetings. Breakout groups may require extra devices, but the video conferencing terminal is always enabled in successful setups due to its role in remote attendance. The final on-list must include exactly the required devices, with 'd' being a mandatory component in all scenarios involving remote participants.

## MR04-011

The required device for the booking is 'e' (Lectern amplification) when the booking is a training session. This is supported by historical records where 'e' was consistently enabled in successful training cases (e.g., R05, R07, R16), even when presentation was not planned. The device is always required in training sessions, as indicated by the policy and the successful on-lists in cases where training is true. Other devices may be required based on additional attributes, but 'e' is the key device for training bookings.

## MR04-012

The required devices for the booking are determined by the attributes of the request. 'Shared whiteboard link' (f) is always required when either a training session is planned or breakout groups are expected. 'Main lighting' (a) and 'Door occupancy sign' (b) are consistently required across all cases. Additional devices like 'Video conferencing terminal' (d) are enabled when breakout groups are present, while 'Projector' (c) and 'Lectern amplification' (e) are activated based on presentation needs. The final on-list must include a, b, and f, with other devices added according to specific attributes like remote attendance or presentation requirements.
