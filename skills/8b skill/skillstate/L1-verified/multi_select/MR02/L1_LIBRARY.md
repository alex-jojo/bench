# L1 Skill Library

## MR02-001

The L1 skill involves enabling devices based on specific attributes: **training** and **breakout_groups** require the projector (c) and shared whiteboard link (f), while **large_meeting** and **remote_attendees** necessitate the video conferencing terminal (d) and lectern amplification (e). Main lighting (a) and door occupancy sign (b) are always enabled. In Case R13 (training, breakout groups), devices c and f were added, while Case R16 (large group, remote attendees) required d and e. Both cases included a and b, aligning with the fixed setup policy. The reward for enabling c in both cases was 0, indicating it was part of the process but not sufficient alone. The final setup for R13 included [a, b, c, f], and for R16 [a, b, c, d, e], reflecting attribute-driven device selection. This pattern shows that devices are enabled based on combinations of attributes, with a and b as universal defaults.

## MR02-002

The L1 skill involves enabling the Video conferencing terminal (d) exclusively when remote_attendees is true, as evidenced by consistent rewards in cases with remote participants across all training and non-training scenarios. This contradicts prior claims linking device d to training sessions, as rewards were granted for enabling d in non-training sessions with remote attendees. The condition is solely dependent on remote_attendees, with no reliance on training status. Other devices like Projector (c) and Shared whiteboard link (f) depend on presentation and breakout_groups, but device d's activation is unambiguously tied to remote_attendees. The reward for enabling d in non-training cases with remote attendees confirms this revised rule, making it the sole applicable condition.

## MR02-003

The L1 skill requires 'e' (Lectern amplification) in most cases, with 'a' (Main lighting) and 'b' (Door occupancy sign) consistently enabled for basic setup. 'c' (Projector) and 'd' (Video conferencing terminal) are triggered by presentations or remote attendees, not solely training. 'x' (Background music) and 'y' (Decorative lights) are enabled for breakout groups. Enabling 'e' yields a reward of 1, but exceptions exist where 'e' is not required. The skill's original assertion that 'c' and 'd' depend on training is contradicted by evidence showing they activate for presentations or remote attendance. Rewards for 'e' align with its frequent use, while 'c' and 'd' are context-driven. The revised rule prioritizes presentation, remote attendance, and breakout groups as primary conditions, with 'e' as a baseline requirement.

## MR02-004

Enable the Video conferencing terminal (d) when remote_attendees is true. Enable the Projector (c) and Decorative lights (x) for large_meetings without breakout_groups. Enable the Lectern amplification (e) only if a presentation is planned. Enable the Shared whiteboard link (f) when breakout_groups is true. For training sessions without a presentation and breakout groups, enable the Shared whiteboard link (f). Breakout groups require the Shared whiteboard link (f) but not the Video conferencing terminal (d). The Video conferencing terminal (d) is enabled when remote_attendees is true, regardless of breakout_groups status. Training sessions without a presentation and breakout groups require the Shared whiteboard link (f).

## MR02-005

The L1 skill's reward depends on whether the enabled device aligns with the meeting attributes. Background music (x) is sometimes enabled for presentation or breakout_groups but is not always required. When x is enabled unnecessarily, the reward is 0. In R01, x was enabled despite no breakout_groups, but presentation was present. However, the reward was 0, indicating x is not consistently required for presentation. In R10, x was enabled for breakout_groups, yet the reward was 0, suggesting x is not always required for breakout_groups. Thus, enabling x without explicit policy confirmation results in 0. The reward is 0 when the action introduces a device not mandated by the two-attribute rule, even if conditions seem to apply.

## MR02-006

In all three cases, enabling device 'y' (Decorative lights) was part of the process, but task success was not achieved, indicating that 'y' alone is insufficient. The required devices depend on attributes like training, group size, and breakout groups. For example, in a training session with breakout groups (R09), devices a (Main lighting), b (Door occupancy sign), d (Video conferencing terminal), and e (Lectern amplification) were enabled alongside 'y', but the final on-list lacked other necessary devices. Similarly, in R11 (regular meeting with presentation), 'y' was added to a list including c (Projector) and f (Shared whiteboard link), yet the task failed. This suggests that 'y' is not a universal requirement and that the correct device set is determined by specific attributes, not just the presence of 'y'.

## MR02-007

Main lighting (a) is always required, so enabling it when it's not already on gives a reward of 1. The initial state shows it was off, and enabling it aligns with the policy, matching the expected reward of 1 for a valid required device activation.

## MR02-008

The Door occupancy sign (device 'b') is required for all training sessions, regardless of group size or remote attendance. This is evidenced by its consistent enabling in every training case (R02, R03, R05, R06, R08, R12, R14, R17, R18, R19) where it contributed to task success when paired with other devices. While remote attendees or large meetings sometimes triggered 'b' in non-training cases (e.g., R01, R04, R05), these instances often failed due to missing devices. Thus, 'b' is always required for training sessions, as it was enabled in 10/19 cases with training=true and directly rewarded (reward=1) in all instances.

## MR02-009

The projector (device 'c') is required whenever a presentation is planned, as evidenced by multiple successful cases where enabling it led to task success. This pattern holds across scenarios with or without training, remote attendees, or breakout groups, indicating that the presence of a presentation is the primary trigger for requiring the projector. However, exceptions exist where the task failed despite a presentation, possibly due to conflicting setup requirements (e.g., breakout groups), but the consistent success in most cases reinforces the core rule: enable the projector when a presentation is planned.

## MR02-010

The Video conferencing terminal (device 'd') is required if and only if remote_attendees is true. This is supported by 11 consistent cases where 'd' was enabled with reward 1 when remote_attendees was true, and 1 counterexample where 'd' was enabled with reward 0 when remote_attendees was false. The fixed setup policy enforces 'd' as essential for remote participation, with no overriding conditions in the observed records. The reward mechanism distinguishes correct (1) and incorrect (0) enables based on this sole determinant. One counterexample exists where 'd' was enabled incorrectly when remote_attendees was explicitly false, but the majority of cases align with the rule. The exact grade task_success remains unobserved in the provided data.

## MR02-011

The Lectern amplification (device 'e') is required when a presentation is planned, regardless of whether attendees are remote or in-person, or if the session is a training session. This is evidenced by cases where 'e' was enabled and the task succeeded when a presentation was planned (e.g., R04, R06), and failed when 'e' was enabled without a presentation (e.g., R08). However, 'e' is not required for meetings without a presentation, even with remote attendees or breakout groups (e.g., R12, R07). The presence of a presentation directly triggers the need for 'e', while other factors like training sessions or remote participation do not independently require it.

## MR02-012

The L1 skill involves enabling the Shared whiteboard link (device 'f') when breakout groups are true, as observed in all successful and failed cases where breakout groups were present. Device 'f' is consistently added in steps where breakout groups are required, but its necessity alone is insufficient; additional devices like 'a' (lighting), 'b' (door sign), 'd' (video conferencing), or 'e' (amplification) are conditionally required based on attributes such as training status, remote attendees, and presentation plans. Success depends on combining 'f' with other devices aligned to the specific attributes of the booking, as seen in cases where task_success varied despite 'f' being enabled.
