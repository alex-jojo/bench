# L1 Skill Library

## MR05-001

The projector (device 'c') is not exclusively tied to breakout groups, as counterexamples show it can be rewarded independently. Training sessions may require additional devices like 'd' and 'x', but 'c' is not consistently mandated by training. Remote attendees necessitate 'd', but 'd' can be enabled without remote attendance. Large meetings may require 'y', but 'y' isn't always enabled. The reward for 'c' appears inconsistent with any single attribute, indicating no reliable condition guarantees its necessity. No device is universally required, and combinations depend on overlapping attributes like training, remote attendance, and presentation needs. The skill's original claims about 'c' for breakout groups and 'y' for large meetings are contradicted by counterexamples where these devices were rewarded or omitted without clear justification. The final rule remains uncertain due to inconsistent evidence across scenarios.

## MR05-002

The Video conferencing terminal ('d') is required for remote attendees, and projector ('c') for presentations. Training sessions require shared whiteboard link ('f') and lectern amplification ('e') when there's a presentation. Breakout groups may necessitate background music ('x') and door occupancy sign ('b'), but these are not consistently rewarded. The initial claim about training requiring 'c' and 'f' was contradicted, as rewards were given without enabling these devices. The correct conditions are: 'd' for remote_attendees, 'c' for presentations, 'e' and 'f' for training with presentations, and 'x'/'b' for breakout groups. However, the task failures suggest missing devices beyond these, indicating incomplete policy alignment.

## MR05-003

The L1 skill involves enabling the 'Lectern amplification' (device 'e') in scenarios where the group is small, all attendees are in-person, there's no training session, no presentation, and breakout groups are planned. However, enabling 'e' alone does not guarantee success, as evidenced by zero reward in both cases (R10 and R16). The 'Main lighting' (device 'a') is consistently required, as it was present in all initial states. Task failure in both cases suggests additional devices (e.g., 'b', 'c', 'f') may be necessary, though their activation steps are not fully observed. The policy appears to require device selection based on attributes like group size and breakout groups, but the exact dependencies remain ambiguous due to incomplete on-list data in failed episodes.

## MR05-004

The L1 skill involves enabling device 'f' in training sessions with breakout groups, but this is not consistently rewarded. Counterexamples show 'f' can be enabled without training (reward 1) or with training but no breakout groups (reward 0). The fixed policy requires evaluating against at most two attributes, but 'f' lacks reliable conditions. Task success depends on precise device matching, and 'f' alone does not guarantee success. Rewards for 'f' are inconsistent, indicating uncertainty in its required conditions. The skill remains unattested due to conflicting evidence.

## MR05-005

The L1 skill involves selecting devices based on the presence of specific attributes: 'd' (Video conferencing terminal) is required when remote_attendees is true, 'c' and 'e' (Projector and Lectern amplification) are needed for presentations, 'f' (Shared whiteboard link) is required for breakout_groups, and 'a' (Main lighting) is enabled for training sessions. Devices are enabled one at a time, with 'x' (Background music) inconsistently used across cases without clear necessity. The final 'ready()' call confirms the correct set, but task success depends on aligning devices with attribute combinations, as evidenced by the cases where partial device sets failed despite enabling 'x' or other devices.

## MR05-006

The L1 skill incorrectly predicted a reward of 1 for enabling 'y' (Decorative lights) in R13, but the observed reward was 0. This contradicts the earlier assumption that 'y' is required with breakout groups. The error shows that 'y' may not be strictly required, even with breakout groups, especially when remote attendees are present. The reward depends on specific combinations of attributes, and 'y' should only be enabled if explicitly needed, not assumed based on breakout groups alone. The correct rule is that 'y' is not guaranteed and must be validated against the exact conditions of each request.

## MR05-007

Main lighting (device 'a') is always required. Other devices are enabled based on specific attributes: Video conferencing terminal ('d') is needed for remote attendees, Projector ('c') for presentations, Lectern amplification ('e') for training sessions, and Shared whiteboard link ('f') for breakout groups. The fixed policy ensures devices are activated according to these conditions, with 'a' consistently enabled first and rewarded across all cases.

## MR05-008

The L1 skill involves enabling the door occupancy sign (device 'b') as the first required device in all scenarios. Additional devices are selected based on specific attributes: the projector (device 'c') is enabled when a presentation is planned, the video conferencing terminal (device 'd') is enabled if remote attendees are present, and the lectern amplification (device 'e') is required for training sessions. The main lighting (device 'a') is always enabled. Breakout groups may necessitate the shared whiteboard link (device 'f'), while other devices like background music (device 'x') or decorative lights (device 'y') are conditionally enabled based on observed patterns in successful outcomes. Each device is activated sequentially, with 'b' consistently required to initiate the setup.

## MR05-009

The projector (device 'c') is required whenever a presentation is planned, regardless of group size, remote attendance, or breakout groups. This is evidenced by consistent rewards (1) across all scenarios where a presentation is true, including large groups, remote attendees, training sessions, and breakout configurations. The single counterexample (reward 0) occurs when presentation is false, aligning with the policy that 'c' is only required when a presentation is explicitly planned. No other attributes influence this requirement, and the reward directly correlates with the presence of a presentation.

## MR05-010

The Video conferencing terminal (device 'd') is required whenever there are remote attendees, regardless of whether it is a training session, presentation, or breakout groups. This is evidenced by multiple cases where enabling 'd' was rewarded and led to task success when remote attendees were present, while cases without remote attendees did not require 'd'. The presence of remote attendees consistently correlates with the necessity of 'd', even when other attributes like training or breakout groups vary.

## MR05-011

The L1 skill for this bucket involves enabling the 'Lectern amplification' (device e) as a mandatory device for all training sessions, regardless of other attributes. Additional devices are conditionally required based on specific attributes: 'Video conferencing terminal' (d) when remote attendees are present, 'Projector' (c) for presentations, 'Main lighting' (a) in most scenarios, and 'Shared whiteboard link' (f) or 'Background music' (x) when breakout groups are planned. 'Door occupancy sign' (b) and 'Decorative lights' (y) are inconsistently enabled but often included in successful setups. The policy prioritizes 'e' for training, with other devices added based on attribute combinations, though exact requirements vary across cases.

## MR05-012

The Shared whiteboard link (device 'f') is required when the booking is a training session and breakout groups are planned. This pattern is observed in case R17, where enabling 'f' contributed to a successful room readiness. However, in cases like R20 (training with breakout groups but no presentation), 'f' was enabled but the task failed, indicating additional device requirements. The device is consistently enabled in training sessions with breakout groups, aligning with the policy that training and breakout groups together necessitate 'f'. Other factors like remote attendance or presentation status do not independently trigger 'f' based on the evidence.
