# L1 Skill Library

## MR06-001

In this bucket, enabling device 'c' (Projector) was attempted in two distinct scenarios. In **R04** (small group, remote attendees, training session), enabling 'c' earned 0 reward but 3 points, yet the final on-list (`a`, `b`, `c`, `e`, `x`) failed readiness. In **R12** (large group, in-person, no training, breakout groups), enabling 'c' also earned 0 reward and 0 points, with the on-list (`a`, `b`, `c`, `d`, `e`, `f`, `x`) failing readiness. Both cases show that enabling the projector alone is insufficient. The success patterns suggest that additional devices (e.g., `d` for remote access in R04, `f` for breakout groups in R12) are required based on attributes like `training`, `remote_attendees`, and `breakout_groups`. The skill highlights that device 'c' is conditionally relevant but not sufficient for readiness, requiring contextual evaluation of all attributes.

## MR06-002

Device 'd' (Video conferencing terminal) is required when remote_attendees is true, as evidenced by cross_feedback cases where enabling 'd' yielded reward 1 in scenarios with remote_attendees=true. In_bucket examples lacked remote_attendees=true, explaining the absence of rewards. The policy requires 'd' specifically for remote attendance, not other attributes like presentation, training, or breakout_groups. The initial analysis incorrectly generalized from in_bucket cases without considering remote_attendees as the critical condition.

## MR06-003

Device 'e' (Lectern amplification) is required when the session is a training, regardless of other attributes. In non-training scenarios, enabling 'e' earned no reward, but in training sessions (with or without presentations/breakout groups), it earned reward 1. The in_bucket examples lacked training, while cross_feedback counterexamples included training, confirming the condition. Task success in counterexamples depended on other devices, not 'e' itself.

## MR06-004

Enable device `f` (Shared whiteboard link) when `presentation` or `remote_attendees` is true. This rule is contradicted by cases where `f` was enabled despite both attributes being false (e.g., in cross_feedback examples with `presentation`=false and `remote_attendees`=false but reward=1). However, the original skill remains the stated condition, and contradictions suggest either additional unaccounted factors or errors in the recorded evidence.

## MR06-005

In the observed cases, enabling device 'x' (Background music) did not contribute to task success, as it was not required in any of the scenarios. The required devices depend on attributes like training, remote_attendees, and large_meeting. For example, training sessions often require devices like projector (c) and lectern amplification (e), while remote attendees necessitate video conferencing (d). Large groups may need shared whiteboard (f), but this was missing in some cases. The final on-list must include all required devices based on the specific attributes of the booking, and adding non-essential devices like 'x' does not improve the outcome.

## MR06-006

The L1 skill involves recognizing that enabling device 'y' (Decorative lights) is not required under any of the observed conditions, as it was added in three distinct cases (R03, R04, R18) but never contributed to task success. In all instances, the reward for enabling 'y' was 0, and the final 'ready' calls failed, indicating that 'y' is not part of the required device set for meetings with presentations, training sessions, or breakout groups. The required devices instead depend on attributes like `presentation`, `training`, or `breakout_groups`, which were present in the initial requests but did not correlate with 'y' being necessary. This aligns with the policy that device requirements are determined by specific attributes, not by device names or general assumptions.

## MR06-007

The L1 skill involves recognizing that device 'a' (Main lighting) is universally required for all bookings, while other devices are conditionally required based on specific attributes. For instance, 'd' (Video conferencing terminal) is needed when remote attendees are present, 'c' (Projector) when a presentation is planned, and 'e' (Lectern amplification) or 'f' (Shared whiteboard link) for training sessions or breakout groups. Large meetings may require 'b' (Door occupancy sign), but extra devices like 'y' (Decorative lights) are not necessary and lead to failure. Success depends on enabling exactly the required devices without additions.

## MR06-008

The reward for enabling device 'b' is 1 when the session involves remote attendees, breakout groups, or training, as these scenarios necessitate the door occupancy sign. Historical errors show that training sessions (R10, R13) and cases with breakout groups (R02) require 'b', even without remote attendees. However, R03's contradiction suggests an exception, but the dominant pattern aligns with the three conditions. The rule is: enable 'b' if remote_attendees, breakout_groups, or training is true.

## MR06-009

The L1 skill involves recognizing that enabling the projector (device 'c') is consistently required when a presentation is planned, regardless of group size or remote attendance. Training sessions necessitate additional devices like lectern amplification ('e') and shared whiteboard links ('f'), while remote attendance often requires the video conferencing terminal ('d'). However, the presence of breakout groups or large meetings does not universally mandate specific devices beyond the projector. Success hinges on precisely matching the required devices to the request's attributes, avoiding extras like decorative lights ('y') which may cause failure. The 'ready()' confirmation must be executed only when the on-list exactly matches the inferred device set based on the request's conditions.

## MR06-010

The L1 skill involves recognizing that enabling device 'd' (Video conferencing terminal) is required whenever remote_attendees is true, as evidenced by its consistent reward in cases with remote participants (e.g., R01, R02, R04, R05, R08, R09, R11, R14, R15, R17, R20). Other devices like 'c' (Projector) are often enabled for presentations, 'e' (Lectern amplification) for training sessions, and 'f' (Shared whiteboard link) for breakout groups. Task success depends on aligning device activation with attributes: 'd' is critical for remote access, while others vary based on presentation, training, or group dynamics. The skill requires mapping attributes to devices and ensuring all required devices are enabled before confirming readiness.

## MR06-011

The L1 skill involves enabling device 'e' (Lectern amplification) whenever the session is a training (training=true), as it is consistently rewarded in all training cases. Device 'c' (Projector) is required when a presentation is planned (presentation=true), and device 'd' (Video conferencing terminal) is needed when remote attendees are present (remote_attendees=true). Breakout groups (breakout_groups=true) correlate with device 'f' (Shared whiteboard link) being enabled, though its necessity is less consistent. Large meetings (large_meeting=true) often include 'a' (Main lighting) and 'b' (Door occupancy sign), but their inclusion is not strictly enforced. The policy requires enabling only the devices explicitly tied to the attributes, avoiding assumptions based on device names. Final validation via 'ready()' confirms the correct set, with failures occurring when extra or missing devices are present.

## MR06-012

The Shared whiteboard link (device `f`) is required **only when** attendees will split into breakout groups (`breakout_groups` is true), regardless of other attributes like presentation, training, group size, or remote attendance. This is supported by 10 consistent cases where enabling `f` earned a reward of 1 when `breakout_groups` was true, and one counterexample where `breakout_groups` was false and enabling `f` earned 0, confirming the condition is strictly tied to `breakout_groups`. Other attributes do not influence this requirement.
