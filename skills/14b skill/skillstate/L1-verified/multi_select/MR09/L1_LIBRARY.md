# L1 Skill Library

## MR09-001

Enabling the projector (c) is commonly required for presentations (presentation=true) but earns partial rewards (1) without additional context-specific devices. Full success depends on combinations: video conferencing (d) for remote attendees, whiteboard links (f) for training or collaboration, and lighting (a) or lectern amplification (e) for breakout groups or large meetings. Isolated enables (e.g., c alone) yield partial rewards but not full success, as the policy mandates complete device sets based on multiple attributes. Exact rules for combinations remain uncertain due to incomplete counterexamples.

## MR09-002

Device 'd' (Video conferencing terminal) is rewarded when remote_attendees or breakout_groups is true, but evidence shows inconsistencies. In scenarios with remote_attendees (even without breakout_groups or presentations), 'd' earned 1 (e.g., cross_feedback example with remote_attendees=true). Breakout_groups=true also correlates with 'd' being rewarded (e.g., R20), but presentation=true cases (R03) contradict the skill’s claim of 0, as 'd' was rewarded there. Remote_attendees may override other conditions, but conflicting examples prevent definitive rule derivation. The reward for 'd' aligns with remote_attendees or breakout_groups, but the exact policy remains uncertain due to overlapping and contradictory cases.

## MR09-003

Device 'e' (Lectern amplification) is required when the session includes a presentation (presentation: true) or is a training session (training: true). This is supported by cases where enabling 'e' earned 1 point (e.g., R11, R15, cross_feedback examples with training/presentation true) and 0 points when neither attribute was true (e.g., R02). The policy confirms requirements depend on these specific attributes, not on other factors like breakout_groups or group size.

## MR09-004

The L1 skill identifies that device 'f' (Shared whiteboard link) is rewarded when enabled but task success depends on aligning other devices with specific attributes. For example, presentations require projector (c) and video conferencing (d), training needs lectern amplification (e), and large meetings may involve lighting (a) or occupancy signs (b). Breakout groups (R20) see 'f' enabled but fail due to missing critical devices like c or d, indicating 'f' alone is insufficient. The reward for 'f' is 1 in all cases, but task success hinges on additional devices matching attributes like remote attendance (d), training (e), or group size (a, b). The rule remains uncertain in scenarios where 'f' is enabled without corresponding devices, as seen in R20 and similar cases.

## MR09-005

The immediate reward for enabling a device depends on whether it is required by the current room setup policy. In R04, enabling x (Background music) is not rewarded (expected 0) despite the skill's claim, suggesting x is not required for breakout groups or large meetings. Similarly, in R08, enabling x is also unrewarded, indicating x is not needed for training sessions with presentations. This contradicts the skill's assertion that x is consistently required in these cases. The correct rule must align with observed rewards: x is only required when explicitly mandated by attributes like remote attendees (d) or large meetings (a, b), but not universally. Thus, enabling x without a specific requirement yields 0 reward.

## MR09-006

Enabling device 'y' (Decorative lights) does not contribute to task success across all observed cases, as it receives 0 reward and is not part of the required device set for any scenario. The action is consistently performed but does not align with any of the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) that determine device requirements. In all three cases (R05, R11, R15), enabling 'y' was unnecessary, as the final on-list included it but task_success remained false. The policy does not mandate 'y' for any combination of attributes, and its inclusion in the on-list does not correlate with successful completion.

## MR09-007

The L1 skill involves recognizing that enabling device 'a' (Main lighting) is frequently required across various scenarios, but its necessity depends on the meeting's attributes. When 'a' is enabled, it often correlates with other devices based on factors like training sessions (e.g., 'c', 'd', 'e'), remote attendance (e.g., 'd'), presentations (e.g., 'c', 'd', 'f'), and breakout groups (e.g., 'b', 'e'). Success in completing the task typically requires enabling 'a' alongside specific combinations of other devices determined by the meeting's size, format, and technical needs, as evidenced by cases like R01 (large group with remote attendees requiring 'a', 'b', 'd') and R06 (small training session with breakout groups needing 'a', 'b', 'd').

## MR09-008

The L1 skill involves recognizing that enabling device 'b' (Door occupancy sign) is required when the meeting involves remote attendees or large groups, but it must be combined with other devices based on specific attributes like training sessions, presentations, or breakout groups. Historical data shows that while 'b' is frequently enabled (10/19 cases), success depends on additional context-specific devices (e.g., 'c', 'd', 'e', 'f') being included in the on-list. The skill requires evaluating the initial request's attributes (e.g., 'remote_attendees', 'large_meeting') to determine if 'b' is necessary and ensuring it is paired with other required devices for task success.

## MR09-009

The L1 skill involves selecting devices based on meeting attributes: projector (c) is required for presentations or training sessions with presentations, video conferencing (d) for remote attendance, and shared whiteboard (f) for breakout groups. Main lighting (a) and door occupancy signs (b) are used for large groups. Enabling unnecessary devices (e.g., projector without presentation/training) earns 0 reward, while missing required devices causes failure. Counterexamples confirm projector (c) is unnecessary in training-only scenarios without presentations, invalidating the earlier rule. The policy links device requirements to specific attributes, with exceptions when attributes are absent. Reward 0 for projector (c) in such cases validates the rule, while uncertainties remain in training-only scenarios without presentations.

## MR09-010

Enabling device **d** (Video conferencing terminal) is required **if and only if** the request specifies that some attendees will join remotely (`remote_attendees` is true). This is the sole condition governing device **d**'s necessity. In all 16 cases, enabling **d** earned a reward of 1 when `remote_attendees` was true (e.g., R01, R04, R07, R11, R12, R14, R16, R18), while no reward was given for enabling **d** when `remote_attendees` was false. Task success (`task_success`) correlated with correct inclusion of **d** when `remote_attendees` was true (e.g., R01, R07, R14, R16) but not always (e.g., R04, R05, R11, R18), indicating other devices may also be required for full success.

## MR09-011

Enabling device 'e' (Lectern amplification) is required for training sessions unless breakout groups are present, as evidenced by its consistent inclusion in successful episodes (R09, R10, R19) and absence in failed ones (R18), but contradicted by a counterexample (cross_feedback) where training was true, breakout groups were true, and enabling 'e' earned 0 reward. This suggests the requirement depends on 'training' being true and 'breakout_groups' being false, though the counterexample introduces uncertainty about exceptions.

## MR09-012

The L1 skill involves enabling the Shared whiteboard link (device 'f') when breakout groups are planned and remote attendees are expected, as observed in cases R04, R13, R14, and R16. This device was rewarded in all instances where it was enabled, but task success varied: R14 succeeded with 'f' included in the final on-list, while R04, R13, and R16 failed despite 'f' being enabled. The pattern suggests 'f' is required for breakout groups with remote participation, but additional devices (e.g., 'a', 'c', 'x' in R14) may also be necessary for success. Cases with training (R13, R16) or presentations (R14) did not uniquely determine 'f's necessity, but its inclusion was consistently rewarded when breakout groups and remote attendees were present.
