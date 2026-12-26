# L1 Skill Library

## MR01-001

The L1 skill involves analyzing device enablement patterns based on task attributes and observed outcomes. In cases where the initial request included a large group with breakout groups (R12), enabling the projector (c) and other devices like lighting (a), door sign (b), and decorative lights (y) occurred, but task failure indicated missing required devices such as the shared whiteboard (f). For training sessions with remote attendees (R14), enabling the projector (c), video conferencing terminal (d), and shared whiteboard (f) was attempted, yet task failure suggested incomplete device selection. The skill requires recognizing that device necessity depends on attributes like training (f), remote attendance (d), or breakout groups (f), and that enabling a device (e.g., c) may contribute points but not guarantee success without aligning all required devices according to policy rules, which may not match intuitive expectations.

## MR01-002

The L1 skill involves selecting devices based on booking attributes: presentation, remote_attendees, training, large_meeting, and breakout_groups. Historical evidence shows device `d` (video conferencing terminal) is often enabled for remote_attendees but insufficient alone, as seen in R05/R06 where task_success was false despite `d` being active. The policy prohibits assuming device requirements based solely on attribute names (e.g., `d` for remote_attendees). Correct device sets depend on attribute combinations: training may require `e` (lectern amplification), presentations may need `c` (projector) and `f` (shared whiteboard), while breakout_groups often include `f`. However, no explicit rules link attributes to devices, leaving some cases (e.g., `d` for remote_attendees) uncertain due to missing evidence on required combinations.

## MR01-003

The reward for enabling device 'e' (Lectern amplification) depends on training or presentation attributes, not group size or breakout groups. However, counterexamples show 'e' was enabled with reward 1 even when training/presentation were false, contradicting this rule. Device 'd' (Video conferencing terminal) is required for remote attendees, while 'f' (Shared whiteboard link) may be needed for presentations. The policy emphasizes attribute-based necessity, but inconsistencies in 'e's reward suggest additional factors or exceptions remain unobserved. Breakout groups alone do not dictate device requirements. Further analysis of unobserved cases is needed to resolve ambiguities in 'e's dependency.

## MR01-004

The L1 skill for this bucket is to recognize that enabling device 'f' (Shared whiteboard link) is not required in the provided scenarios, as all attempts to enable it resulted in 0 reward despite varying attributes like training, presentation, or group size. The initial hypothesis linking 'f' to training/presentation is unsupported by the evidence, as no valid reward was recorded for 'f' in cases where those attributes were true or false. The rule remains uncertain due to insufficient data to determine conditions under which 'f' is required, as all tested scenarios failed to justify its activation. The applicable condition and reward cannot be conclusively defined with the current evidence.

## MR01-005

The L1 skill involves recognizing that enabling device 'x' (Background music) is never required based on the given attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). Across three cases, enabling 'x' yielded zero reward, indicating it is not part of the required device set under any condition. Correct device selection depends on specific attribute combinations: e.g., projector (c) for presentations, video conferencing (d) for remote attendees, and lectern amplification (e) for training. The failed task_success in all cases highlights that the required devices (e.g., a, b, c, d, e in R09/R13; a, b, d, e, f in R17) were incomplete or incorrect, emphasizing the need to strictly align device choices with the policy's attribute-based rules rather than assuming device necessity from names or partial patterns.

## MR01-006

Enabling device 'y' (Decorative lights) is not required under any of the observed conditions. In all cases where 'y' was enabled, the reward remained 0, and task success was not achieved until additional devices (e.g., projector 'c') were added. The evidence shows that 'y' was enabled in four distinct scenarios with varying attributes (large/small groups, remote attendance, training status, breakout groups), but none of these contexts indicated a requirement for 'y' based on the task policy. The successful on-lists in case outcomes included devices like 'a', 'b', 'c', 'd', 'e', 'f', but 'y' was never part of the final required set, confirming it is not conditionally required for any attribute combination.

## MR01-007

The L1 skill involves enabling devices based on meeting attributes: Main lighting (a) is often required but not always, while Video conferencing terminal (d) is needed for remote attendees, Lectern amplification (e) for presentations or training, Shared whiteboard link (f) for breakout groups or training, and Projector (c) for large meetings. Decorative lights (y) and Background music (x) are rarely required. Success depends on precise combinations; extra devices or missing critical ones (like d for remote sessions) lead to failure.

## MR01-008

The L1 skill involves recognizing that enabling device 'b' (Door occupancy sign) is frequently required when the request includes remote attendees or training sessions, as evidenced by 19 cases where it was rewarded. However, task success depends on the correct combination of devices based on attributes like presentation, remote attendance, training, group size, and breakout groups. For example, in scenarios with remote attendees (e.g., R01, R03, R04), 'b' was enabled alongside other devices like 'c' (Projector) or 'd' (Video conferencing terminal). Yet, success also required avoiding unnecessary devices (e.g., R05 failed due to adding 'y' unnecessarily). The policy links 'b' to remote access or training contexts, but the full required set varies, necessitating careful alignment with the request's specific attributes to avoid missing or extra devices.

## MR01-009

Enabling the projector (device 'c') is required whenever the booking includes a presentation, as historical records show that device 'c' was consistently enabled in cases where the initial request mentioned a presentation. This pattern holds across multiple scenarios, including small and large groups, with or without remote attendees, training sessions, or breakout groups, indicating that the presence of a presentation is the primary condition for requiring the projector.

## MR01-010

The L1 skill involves selecting devices based on booking attributes: 'd' (Video conferencing terminal) is required only when remote_attendees is true. 'c' (Projector) is needed for presentations, 'e' (Lectern amplification) and 'f' (Shared whiteboard link) for training sessions. Unrelated devices (e.g., 'x' or 'y') are invalid. The reward is 1 for enabling required devices (e.g., 'd' when remote_attendees is true) and 0 for unnecessary ones (e.g., 'd' when remote_attendees is false). Final success depends on exact on-list matching required devices, as seen in cases where extra devices caused failure. Cross-feedback confirms that enabling 'd' without remote_attendees leads to zero reward, validating the strict attribute-driven policy.

## MR01-011

Device 'e' (Lectern amplification) is required if and only if the booking includes a presentation. This is supported by consistent rewards for enabling 'e' in cases with presentations (e.g., R01, R03, R04, R09) and the absence of 'e' in cases without presentations (e.g., R12, R14). The policy aligns with this pattern, as presentations necessitate amplification for clarity, while other attributes like training, group size, or breakout groups do not independently dictate 'e's requirement. The one counterexample (R13) involves a reward of 0 for enabling 'e' when no presentation is planned, which aligns with the rule, suggesting the claim remains valid.

## MR01-012

The L1 skill involves recognizing that enabling the Shared whiteboard link (device `f`) is required when the request includes a presentation or training session with remote attendees and breakout groups. Success depends on enabling exactly this device without adding unnecessary ones, as seen in cases where failure occurred due to incorrect additions. The conditions are: (presentation OR training) AND remote_attendees AND breakout_groups. Counterexamples confirm that `f` is unnecessary without presentation/training or without breakout_groups, even with remote attendees.
