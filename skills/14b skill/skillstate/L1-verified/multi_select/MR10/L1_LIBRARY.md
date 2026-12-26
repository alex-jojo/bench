# L1 Skill Library

## MR10-001

In this bucket, enabling device 'c' (Projector) was attempted in two distinct scenarios. In **R03** (small group, remote attendees, training, presentation, breakout groups), device 'c' was added to the on-list but the task failed, indicating additional devices like 'a' (Main lighting), 'b' (Door occupancy sign), 'f' (Shared whiteboard link), and 'x' (Background music) were later enabled. In **R19** (large group, in-person, no training, no presentation, breakout groups), 'c' was added to an initial on-list containing 'b' and 'f', but the task still failed, suggesting missing devices like 'a' (Main lighting) and possibly others. Both cases show that enabling 'c' alone is insufficient, and the required devices depend on attributes like group size, attendance mode, training status, and breakout groups, with task success requiring a full set of context-specific devices.

## MR10-002

In this bucket, enabling device 'd' (Video conferencing terminal) is not rewarded when the meeting has no remote attendees (remote_attendees=false), even if breakout groups are planned. Both cases (R05 and R14) involved in-person meetings with breakout groups, and enabling 'd' earned 0 reward, indicating it is unnecessary here. The task success in both cases failed after 'ready()', suggesting other required devices (like 'a' Main lighting, 'b' Door occupancy sign) were enabled but missed critical components. The pattern shows that device 'd' is not required when remote_attendees is false, despite breakout groups, and its enablement does not contribute to task success in these scenarios.

## MR10-003

The L1 skill involves recognizing that enabling device 'e' (Lectern amplification) is conditionally required in training sessions with presentations, as evidenced by a reward of 1 in such cases (e.g., R04), but not universally necessary. However, in regular meetings with presentations (e.g., R14), enabling 'e' earned 0, contradicting the claim of universal necessity. The uncertainty arises from cases like R18, where 'e' was enabled in a training session with breakout groups but earned 0, and scenarios without explicit rules (e.g., training without breakout groups) where device requirements remain unconfirmed. The skill requires evaluating device necessity based on the interplay of attributes like training status, presentation presence, and breakout groups, rather than assuming requirements from attribute names alone.

## MR10-004

In this bucket, enabling device 'f' (Shared whiteboard link) was allowed in both cases but earned no reward, only points (1 in R16, 0 in R19). The initial requests differed: R16 involved a small group with remote attendees, a training session, and a presentation, while R19 involved a large group with in-person attendance, no training, and breakout groups. In both, device 'f' was added to the 'on' list, but task success remained false when 'ready' was called, indicating incomplete device selection. The skill highlights that device 'f' is sometimes required (e.g., for training sessions or presentations) but not always, and that other devices (like projector 'c', video conferencing 'd', etc.) are needed based on attributes like group size, remote attendance, or breakout groups. Feedback timing shows that enabling 'f' contributes to points but not to task success, requiring additional context-specific device selections.

## MR10-005

Enabling device 'x' (Background music) is not required under any of the observed conditions, as all attempts to enable it resulted in zero reward, indicating it is not part of the required device set for any combination of attributes (small/large group, remote attendance, training, presentation, breakout groups) present in the cases.

## MR10-006

The L1 skill involves recognizing that enabling device 'y' (Decorative lights) is not required in any of the observed scenarios, as evidenced by the zero reward in all cases where it was enabled (R14, R16, R18). Despite being added to the 'on' list, 'y' does not contribute to task success, indicating it is never a required device under the given conditions. The correct device set depends on attributes like training status, presentation, and group size, which are evaluated independently. The analysis shows that 'y' is consistently unnecessary, while other devices (e.g., 'a', 'b', 'd') are enabled in some cases but not universally required, highlighting the need to align device selection with specific task attributes rather than general assumptions.

## MR10-007

The L1 skill for this bucket involves recognizing that enabling the Main lighting (device 'a') is consistently required across all meeting scenarios, regardless of specific attributes like group size, remote attendance, or training sessions. Historical records show that enabling 'a' is rewarded in 19 out of 19 cases, indicating it is a universal prerequisite. However, task success depends on additional devices being enabled based on meeting-specific conditions (e.g., video conferencing for remote attendees, projectors for presentations, etc.), which are not captured by the 'a' device alone. The pattern highlights that 'a' is always required, but other devices are conditionally necessary according to the meeting's attributes.

## MR10-008

The Door occupancy sign (device 'b') is consistently required across all scenarios, regardless of meeting attributes such as group size, remote attendance, training sessions, presentations, or breakout groups. Historical records show that 'b' was enabled in every case, and its inclusion was associated with task success in some instances, though not exclusively. This suggests that 'b' is a universally required device for all bookings, possibly serving as a standard setup element.

## MR10-009

The projector (c) is required when a presentation is planned (presentation=true) and breakout_groups is false. It is excluded if breakout_groups are present, regardless of other factors. Remote attendees (d) are enabled if remote_attendees=true, shared whiteboard (f) if training=true, and base devices (a,b) are always on. Extra devices like y or x are not required and cause failure if included. The reward for enabling c is 1 only when presentation=true and breakout_groups=false; otherwise, 0. Counterexamples confirm that breakout_groups negate the projector requirement even with a presentation, and no presentation also results in 0 reward for c.

## MR10-010

Enable the Video conferencing terminal (d) when remote_attendees is true, as it is consistently rewarded 1 in cases with remote participation and 0 when absent. Other devices like Main lighting (a) and Door occupancy sign (b) may be part of standard setup but lack clear conditional rules based on the evidence. The counterexample confirms d is only required when remote attendees are present, aligning with the reward pattern.

## MR10-011

The L1 skill involves identifying that enabling device **e** (Lectern amplification) is always required for training sessions, as evidenced by consistent reward in all cases where training was true. Other devices like **c** (Projector) are conditionally required when a presentation is planned, while **d** (Video conferencing terminal) is needed for remote attendees. The required set includes **a** (Main lighting), **b** (Door occupancy sign), and **e** for training, with **c** or **d** added based on presentation or remote attendance. Failure occurs when extra devices (e.g., **x** for background music) are included or when critical devices like **e** are missing.

## MR10-012

Enable device 'f' (Shared whiteboard link) when breakout_groups is true and remote_attendees is true. All four consistent cases involve both conditions being true, earning +1 reward. The counterexample confirms device 'f' is not required when remote_attendees is false despite breakout_groups being true, validating the condition. No contradictions exist in the observed cases.
