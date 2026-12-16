# L1 Skill Library

## MR02-001

The L1 skill involves enabling devices based on specific attributes: **training** and **breakout_groups** require the projector (c) and shared whiteboard link (f), while **large_meeting** and **remote_attendees** necessitate the video conferencing terminal (d) and lectern amplification (e). Main lighting (a) and door occupancy sign (b) are always enabled. In Case R13 (training, breakout groups), devices c and f were added, while Case R16 (large group, remote attendees) required d and e. Both cases included a and b, aligning with the fixed setup policy. The reward for enabling c in both cases was 0, indicating it was part of the process but not sufficient alone. The final setup for R13 included [a, b, c, f], and for R16 [a, b, c, d, e], reflecting attribute-driven device selection. This pattern shows that devices are enabled based on combinations of attributes, with a and b as universal defaults.

## MR02-002

The L1 skill involves enabling the Video conferencing terminal (d) for all training sessions, as evidenced by its consistent activation across cases R09, R11, and R15. Devices like the Projector (c) and Shared whiteboard link (f) are conditionally required based on presentation and breakout groups, but their activation varied. The Lectern amplification (e) was enabled in training cases without presentations, suggesting it is required for training regardless of other attributes. However, none of the cases achieved task success, indicating potential gaps in device selection based on attribute combinations.

## MR02-003

The L1 skill involves enabling the 'e' (Lectern amplification) device as a consistent requirement across all cases, likely due to its role in supporting verbal communication. Additional devices vary based on specific attributes: 'a' (Main lighting) and 'b' (Door occupancy sign) are enabled in all cases, possibly for basic room setup. 'c' (Projector) and 'd' (Video conferencing terminal) are enabled in training sessions (R15, R20) when remote attendees or presentations are involved. 'x' (Background music) and 'y' (Decorative lights) are conditionally enabled in non-training scenarios (R10) with breakout groups. The skill emphasizes enabling 'e' first, followed by context-specific devices, and confirming readiness with 'ready' after all required devices are enabled. Patterns show that training and remote attendance increase device complexity, while breakout groups may require ambient lighting ('x') or decorative elements ('y').

## MR02-004

Enable the Shared whiteboard link (f) for all meetings with a presentation, training sessions, or breakout groups. Enable the Video conferencing terminal (d) when remote attendees are present. For training sessions without a presentation, ensure the Shared whiteboard link (f) is enabled, and avoid the Lectern amplification (e) unless a presentation is planned. Large groups require additional devices like the Projector (c) and Decorative lights (x) when no breakout groups are involved, while breakout groups necessitate the Shared whiteboard link (f) but not the Video conferencing terminal (d).

## MR02-005

The L1 skill involves selecting devices based on the meeting attributes: **presentation**, **remote_attendees**, **breakout_groups**, and **large_meeting**. Key patterns include:
- **Main lighting (a)** is always enabled.
- **Door occupancy sign (b)** is required when **remote_attendees** or **breakout_groups** are true.
- **Projector (c)** and **Lectern amplification (e)** are enabled for **presentation**.
- **Video conferencing terminal (d)** is required for **remote_attendees**.
- **Shared whiteboard link (f)** is enabled for **breakout_groups**.
- **Background music (x)** is included when **presentation** or **breakout_groups** are true.
Devices are enabled one at a time, and the room is confirmed ready only when the final on-list matches the required set. Missing or extra devices result in task failure. Evidence from cases R01 and R10 shows that **x** (background music) is sometimes included but not always required, while **f** (shared whiteboard link) is inconsistently enabled for breakout groups. The policy emphasizes that device requirements depend on at most two attributes, with **a** (main lighting) and **b** (door sign) being universally required.

## MR02-006

In all three cases, enabling device 'y' (Decorative lights) was part of the process, but task success was not achieved, indicating that 'y' alone is insufficient. The required devices depend on attributes like training, group size, and breakout groups. For example, in a training session with breakout groups (R09), devices a (Main lighting), b (Door occupancy sign), d (Video conferencing terminal), and e (Lectern amplification) were enabled alongside 'y', but the final on-list lacked other necessary devices. Similarly, in R11 (regular meeting with presentation), 'y' was added to a list including c (Projector) and f (Shared whiteboard link), yet the task failed. This suggests that 'y' is not a universal requirement and that the correct device set is determined by specific attributes, not just the presence of 'y'.

## MR02-007

Main lighting (a) is always required. The projector (c) is enabled when a presentation is planned. The video conferencing terminal (d) is required for remote attendees. The shared whiteboard link (f) is needed for training sessions. Lectern amplification (e) is activated during presentations. These patterns align with the observed cases where devices were successfully enabled based on the specified attributes, ensuring the room is properly configured for the meeting type and participant setup.

## MR02-008

The Door occupancy sign (device 'b') is required for all training sessions, regardless of group size or remote attendance. This is evidenced by its consistent enabling in every training case (R02, R03, R05, R06, R08, R12, R14, R17, R18, R19) where it contributed to task success when paired with other devices. While remote attendees or large meetings sometimes triggered 'b' in non-training cases (e.g., R01, R04, R05), these instances often failed due to missing devices. Thus, 'b' is always required for training sessions, as it was enabled in 10/19 cases with training=true and directly rewarded (reward=1) in all instances.

## MR02-009

The projector (device 'c') is required whenever a presentation is planned, as evidenced by multiple successful cases where enabling it led to task success. This pattern holds across scenarios with or without training, remote attendees, or breakout groups, indicating that the presence of a presentation is the primary trigger for requiring the projector. However, exceptions exist where the task failed despite a presentation, possibly due to conflicting setup requirements (e.g., breakout groups), but the consistent success in most cases reinforces the core rule: enable the projector when a presentation is planned.

## MR02-010

The Video conferencing terminal (device 'd') is required whenever remote attendees are planned. Across all cases, device 'd' was consistently enabled when 'remote_attendees' was true, regardless of other attributes like training or presentation. This aligns with the fixed setup policy, where 'd' is essential for remote participation. No other attribute combination overrides this requirement, making 'remote_attendees' the sole determinant for enabling 'd' in the observed records.

## MR02-011

The Lectern amplification (device 'e') is required when a presentation is planned, regardless of whether attendees are remote or in-person, or if the session is a training session. This is evidenced by cases where 'e' was enabled and the task succeeded when a presentation was planned (e.g., R04, R06), and failed when 'e' was enabled without a presentation (e.g., R08). However, 'e' is not required for meetings without a presentation, even with remote attendees or breakout groups (e.g., R12, R07). The presence of a presentation directly triggers the need for 'e', while other factors like training sessions or remote participation do not independently require it.

## MR02-012

The L1 skill involves enabling the Shared whiteboard link (device 'f') when breakout groups are true, as observed in all successful and failed cases where breakout groups were present. Device 'f' is consistently added in steps where breakout groups are required, but its necessity alone is insufficient; additional devices like 'a' (lighting), 'b' (door sign), 'd' (video conferencing), or 'e' (amplification) are conditionally required based on attributes such as training status, remote attendees, and presentation plans. Success depends on combining 'f' with other devices aligned to the specific attributes of the booking, as seen in cases where task_success varied despite 'f' being enabled.
