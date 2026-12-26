# L1 Skill Library

## MR11-001

The L1 skill involves recognizing that enabling the projector (device 'c') is required when a presentation is planned (presentation=true) but not sufficient for task success. Counterexamples (e.g., R11) show 'c' alone fails in breakout groups (breakout_groups=true), indicating additional devices (e.g., d, e, f) may be required. The policy links 'c' to presentations, yet training (training=true) or remote attendance (remote_attendees=true) may necessitate further devices. Uncertainty remains in cases where attributes like breakout_groups or training are unlinked to explicit device rules, as seen in feedback where 'c'’s necessity depends on context beyond presentation status.

## MR11-002

The L1 skill involves recognizing that device 'd' (Video conferencing terminal) is conditionally required based on remote_attendees, not universally. In R08 (training with breakout groups, no remote attendees), 'd' was not enabled (reward 0), contradicting the claim that it's always required. In R17 (presentation with large group, no remote attendees), 'd' was also not enabled (reward 0). However, in cases with remote_attendees, enabling 'd' sometimes earned reward 1 (e.g., when remote attendees were present), but other instances with remote_attendees showed 'd' not being required (reward 0). This indicates 'd' is required only when remote_attendees is true, but even this is inconsistent. The skill must acknowledge uncertainty due to conflicting evidence, as the data does not definitively establish a universal rule for 'd' beyond its association with remote_attendees.

## MR11-003

The L1 skill involves recognizing that enabling device 'e' (Lectern amplification) is required for training sessions but understanding that additional devices are needed based on attributes like group size, remote attendance, and breakout groups. However, the provided cases show that even when 'e' is enabled, the task fails due to missing or incorrect devices, indicating the need to evaluate all attributes and consult the device catalog to determine the complete required set, ensuring no extra or missing devices are included.

## MR11-004

The L1 skill involves enabling the Shared whiteboard link (f) in all training scenarios, as seen in cases R15, R17, and R20, regardless of presentation plans or group size. Devices like the Video conferencing terminal (d) are consistently enabled when remote attendees are present (R15) or during presentations (R15, R17), while Background music (x) appears in training sessions without presentations (R20). Main lighting (a) and Door occupancy sign (b) are enabled in large groups (R15, R17) or when in-person attendance is confirmed (R17). The Lectern amplification (e) and Projector (c) are required for presentations (R15, R17) and training sessions, with variations in additional devices like x based on specific conditions.

## MR11-005

The L1 skill involves analyzing device usage patterns based on task attributes and historical outcomes. In the provided cases, enabling device 'x' (Background music) consistently earned zero reward and did not contribute to task success, indicating it is unnecessary across scenarios. For training sessions (e.g., R01, R20), devices like 'c' (Projector) and 'e' (Lectern amplification) were enabled but failed to ensure success, suggesting additional requirements (e.g., 'f' for shared whiteboard) may be unmet. Remote attendance (R20) required 'd' (Video conferencing terminal), which was enabled but insufficient. Breakout groups (R11) involved 'f' (Shared whiteboard link), yet the task still failed, implying missing devices or incorrect combinations. The key pattern is that device selection must align with attributes (presentation, training, remote_attendees) and avoid non-essential items like 'x', as their inclusion does not improve outcomes.

## MR11-006

The L1 skill involves recognizing that enabling device 'y' (Decorative lights) is not sufficient for task success across varying contexts. In all three cases (R08, R13, R19), enabling 'y' contributed to partial progress (earning 1-2 points) but did not complete the required device setup. The action occurred in scenarios with differing attributes: small/large groups, in-person/remote attendance, training/regular meetings, and breakout groups. Despite 'y' being enabled in each case, the final 'ready()' call failed due to missing required devices, indicating that 'y' is not a standalone solution. The skill requires understanding that device 'y' may be part of the solution but must be combined with other context-specific devices (e.g., 'a', 'b', 'c', 'd', 'e', 'f') based on the request's attributes, as seen in the case outcomes where additional devices were enabled before submission. The immediate reward for enabling 'y' is 0 when it does not complete the required setup, even if valid, as it lacks contextual completeness.

## MR11-007

The L1 skill involves recognizing that enabling device 'a' (Main lighting) is always required, as it appears in all successful cases. For other devices, 'b' (Door occupancy sign) is typically enabled in large group scenarios, 'c' (Projector) when a presentation is planned, 'd' (Video conferencing terminal) for remote attendees, and 'e' (Lectern amplification) during training sessions. Device 'f' (Shared whiteboard link) is conditionally used, often in breakout group settings, but its inclusion does not guarantee task success. The skill requires applying these patterns to enable the correct devices based on the booking's attributes while avoiding unnecessary additions.

## MR11-008

The L1 skill involves recognizing that enabling the Door occupancy sign (device 'b') is often required when the booking includes remote attendees or a large group, as observed in cases where these conditions were present and 'b' was enabled with a reward. However, success also depends on other devices being correctly enabled based on attributes like presentation, training, and breakout groups, as seen in cases where additional devices were needed for a complete setup. The skill requires identifying patterns in the initial request conditions and correlating them with the necessary device actions, ensuring that 'b' is enabled when remote or large-group scenarios are indicated, while avoiding unnecessary devices that could lead to task failure.

## MR11-009

The L1 skill involves identifying required devices based on booking attributes. The projector (c) is required when a presentation is planned (presentation: true), as evidenced by reward 1 in cases where it was enabled during presentations and reward 0 when absent. Video conferencing (d) is needed for remote attendees (remote_attendees: true), while shared whiteboard (f) is required for breakout groups (breakout_groups: true). Main lighting (a) and lectern amplification (e) are consistently required in training sessions (training: true), regardless of other attributes. These conditions are validated by in_bucket examples and counterexamples, confirming each device's activation is tied to specific attributes without overlap or dependency on other factors.

## MR11-010

The L1 skill involves enabling the video conferencing terminal (d) when remote_attendees is true, as seen in cases with 'some people will join remotely' (reward 1). Projector (c) and lectern amplification (e) are required for presentations (presentation=true), while shared whiteboard link (f) is needed for training (training=true) or breakout_groups=true. Door occupancy sign (b) and background music (x) may be used in large_meeting=true scenarios but are not universally required. Counterexamples confirm d is unnecessary when remote_attendees=false (reward 0), and enabling d when remote_attendees=false also earns 0. The skill emphasizes checking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine required devices, ensuring no extras are enabled, as evidenced by successful 'ready()' calls in cases with correct device sets.

## MR11-011

The L1 skill for this bucket is to recognize that device 'e' (Lectern amplification) is required whenever the meeting is classified as large (large_meeting is true), regardless of other attributes like presentation, remote attendance, or training status. This pattern is observed across all cases in the bucket, where 'e' was enabled in every scenario involving a large group, even when other factors (e.g., presentation, training, remote attendees) varied. The presence of 'e' correlates consistently with the 'large_meeting' attribute being true, indicating that this device is always necessary for large group bookings.

## MR11-012

The L1 skill involves recognizing that device 'f' (Shared whiteboard link) is required when breakout_groups is true, as evidenced by 9 consistent cases where enabling 'f' earned a reward of 1 in such scenarios. The counterexample confirms 'f' is not required when breakout_groups is false. However, one uncertain case (where prediction was null but expected reward was 1) suggests potential interactions with other attributes like presentation status or training type, though these remain unverified due to limited data. The policy aligns with this pattern, emphasizing attribute combinations over single factors.
