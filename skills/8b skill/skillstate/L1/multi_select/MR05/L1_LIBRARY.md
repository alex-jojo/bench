# L1 Skill Library

## MR05-001

The L1 skill involves enabling the projector (device 'c') when breakout groups are present, as seen in all three cases (R10, R13, R20). For training sessions, additional devices like the video conferencing terminal ('d') and background music ('x') are enabled. Remote attendees necessitate the video conferencing terminal ('d'), while large meetings require decorative lights ('y'). However, no single device is universally required, and combinations depend on attributes like training, breakout groups, and remote attendance. The projector is consistently enabled across cases, suggesting it is required for breakout groups, but its inclusion alone does not guarantee success, as other devices may also be needed based on the meeting type.

## MR05-002

The L1 skill involves enabling the Video conferencing terminal ('d') as a common initial step, but additional devices vary based on attributes: training sessions require projector ('c'), lectern amplification ('e'), and shared whiteboard link ('f'), while breakout groups may necessitate background music ('x') and door occupancy sign ('b'). However, both cases failed to complete the task, indicating that the correct device set was not fully enabled, likely due to misalignment with the policy's conditional requirements for large meetings and breakout groups.

## MR05-003

The L1 skill involves enabling the 'Lectern amplification' (device 'e') in scenarios where the group is small, all attendees are in-person, there's no training session, no presentation, and breakout groups are planned. However, enabling 'e' alone does not guarantee success, as evidenced by zero reward in both cases (R10 and R16). The 'Main lighting' (device 'a') is consistently required, as it was present in all initial states. Task failure in both cases suggests additional devices (e.g., 'b', 'c', 'f') may be necessary, though their activation steps are not fully observed. The policy appears to require device selection based on attributes like group size and breakout groups, but the exact dependencies remain ambiguous due to incomplete on-list data in failed episodes.

## MR05-004

The L1 skill involves enabling the Shared whiteboard link (device 'f') when a training session is confirmed and breakout groups are planned, as evidenced by cases R11, R12, and R18. This device is consistently enabled across all training scenarios, though task success remains unattested. Other devices like the Projector ('c') and Video conferencing terminal ('d') are linked to presentation and remote attendance attributes, respectively, but their inclusion varies based on specific conditions. The fixed setup policy requires evaluating device necessity against at most two attributes, with 'f' tied to training and breakout groups. However, the final on-list must align precisely with required devices, and enabling 'f' alone does not guarantee success, as seen in all three cases.

## MR05-005

The L1 skill involves selecting devices based on the presence of specific attributes: 'd' (Video conferencing terminal) is required when remote_attendees is true, 'c' and 'e' (Projector and Lectern amplification) are needed for presentations, 'f' (Shared whiteboard link) is required for breakout_groups, and 'a' (Main lighting) is enabled for training sessions. Devices are enabled one at a time, with 'x' (Background music) inconsistently used across cases without clear necessity. The final 'ready()' call confirms the correct set, but task success depends on aligning devices with attribute combinations, as evidenced by the cases where partial device sets failed despite enabling 'x' or other devices.

## MR05-006

The L1 skill involves enabling device 'y' (Decorative lights) when breakout groups are present, as both cases with breakout groups (R11 and R13) included 'y' in their final setup. For remote attendees, device 'd' (Video conferencing terminal) is required, as seen in R13. Training sessions and presentations necessitate devices 'c' (Projector) and 'e' (Lectern amplification), evident in R11. Main lighting ('a') is always enabled. However, 'y' was rewarded 0 in both cases, indicating it may not be strictly required but is commonly included. The final setup depends on attributes like breakout groups and remote attendance, with 'd' and 'y' tied to specific conditions.

## MR05-007

Main lighting (device 'a') is always required. Other devices are enabled based on specific attributes: Video conferencing terminal ('d') is needed for remote attendees, Projector ('c') for presentations, Lectern amplification ('e') for training sessions, and Shared whiteboard link ('f') for breakout groups. The fixed policy ensures devices are activated according to these conditions, with 'a' consistently enabled first and rewarded across all cases.

## MR05-008

The L1 skill involves enabling the door occupancy sign (device 'b') as the first required device in all scenarios. Additional devices are selected based on specific attributes: the projector (device 'c') is enabled when a presentation is planned, the video conferencing terminal (device 'd') is enabled if remote attendees are present, and the lectern amplification (device 'e') is required for training sessions. The main lighting (device 'a') is always enabled. Breakout groups may necessitate the shared whiteboard link (device 'f'), while other devices like background music (device 'x') or decorative lights (device 'y') are conditionally enabled based on observed patterns in successful outcomes. Each device is activated sequentially, with 'b' consistently required to initiate the setup.

## MR05-009

The projector (device 'c') is required whenever a presentation is planned, regardless of group size, remote attendance, or breakout groups. This is evidenced by multiple cases where enabling 'c' yielded a reward (1) and contributed to successful room readiness, including scenarios with large groups, remote attendees, training sessions, and both in-person and breakout group configurations. The consistent trigger across all successful instances was the presence of a presentation, aligning with the policy that devices are enabled based on specific attributes rather than assumptions about their necessity.

## MR05-010

The Video conferencing terminal (device 'd') is required whenever there are remote attendees, regardless of whether it is a training session, presentation, or breakout groups. This is evidenced by multiple cases where enabling 'd' was rewarded and led to task success when remote attendees were present, while cases without remote attendees did not require 'd'. The presence of remote attendees consistently correlates with the necessity of 'd', even when other attributes like training or breakout groups vary.

## MR05-011

The L1 skill for this bucket involves enabling the 'Lectern amplification' (device e) as a mandatory device for all training sessions, regardless of other attributes. Additional devices are conditionally required based on specific attributes: 'Video conferencing terminal' (d) when remote attendees are present, 'Projector' (c) for presentations, 'Main lighting' (a) in most scenarios, and 'Shared whiteboard link' (f) or 'Background music' (x) when breakout groups are planned. 'Door occupancy sign' (b) and 'Decorative lights' (y) are inconsistently enabled but often included in successful setups. The policy prioritizes 'e' for training, with other devices added based on attribute combinations, though exact requirements vary across cases.

## MR05-012

The Shared whiteboard link (device 'f') is required when the booking is a training session and breakout groups are planned. This pattern is observed in case R17, where enabling 'f' contributed to a successful room readiness. However, in cases like R20 (training with breakout groups but no presentation), 'f' was enabled but the task failed, indicating additional device requirements. The device is consistently enabled in training sessions with breakout groups, aligning with the policy that training and breakout groups together necessitate 'f'. Other factors like remote attendance or presentation status do not independently trigger 'f' based on the evidence.
