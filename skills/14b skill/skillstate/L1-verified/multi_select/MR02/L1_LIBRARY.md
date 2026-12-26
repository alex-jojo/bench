# L1 Skill Library

## MR02-001

In this task, the required devices depend on specific attributes of the booking. For example, in case R13 (small group, in-person training with breakout groups), enabling the projector (device 'c') did not contribute to task success, suggesting it may not be required for this configuration. Similarly, in case R16 (large group, remote attendees, regular meeting), enabling 'c' also failed to achieve success. The data indicates that device 'c' is not always required, and the correct set of devices must align with the booking's attributes (e.g., training status, remote participation, group size) as defined by the venue's fixed setup policy. The skill involves identifying which devices are necessary based on these attributes, ensuring that the final on-list matches the required set without unnecessary additions.

## MR02-002

In observed cases, device 'd' (Video conferencing terminal) was required when remote_attendees was true, as evidenced by reward 1 for enabling it in such scenarios. Device 'a' (Main lighting) was consistently enabled across all scenarios, suggesting it is a baseline requirement. Other devices like 'c' (Projector) and 'e' (Lectern amplification) were conditionally enabled based on attributes like presentation or training, but their necessity was not definitively confirmed. Task failures often stemmed from missing required devices (e.g., 'd' when remote_attendees was true) rather than unnecessary enables. The policy aligns device requirements with specific attributes, but explicit rules linking attributes to devices remain unclear in some cases.

## MR02-003

Enabling device 'e' (Lectern amplification) earns 1 reward only in training sessions with large groups (e.g., R10 counterexample), but earns 0 in other scenarios like small groups with breakout sessions (R15, R20). Its necessity appears tied to training status and group size, though conflicting outcomes suggest ambiguity. The data does not confirm a clear rule, leaving uncertainty about other attribute combinations (e.g., presentations, remote attendance).

## MR02-004

The L1 skill involves recognizing that enabling device 'f' (Shared whiteboard link) is relevant in scenarios with presentations, as seen in cases R01, R11, and R13, where it was added to the on-list despite varying conditions like remote attendance, group size, and training status. However, a reward of 0 indicates that 'f' alone is insufficient for task success, requiring additional devices based on attributes such as remote_attendees (d), training (e), or breakout_groups (possibly f). The skill emphasizes evaluating multiple attributes (e.g., presentation, training, group size) to determine required devices, as evidenced by the differing on-list configurations across cases and the necessity of checking all conditions before confirming the room is ready.

## MR02-005

The L1 skill involves identifying required devices based on meeting attributes. When a presentation is planned, enable the projector (c) and shared whiteboard (f). For remote attendees, activate the video conferencing terminal (d). Training sessions require lectern amplification (e). Large groups necessitate the door occupancy sign (b) and main lighting (a). Breakout groups may require shared whiteboard (f), but evidence shows it's not always enabled. Background music (x) is not required in observed cases. Device selection depends on specific conditions, with rewards given only for correct enables, and final success requiring all required devices enabled without extras.

## MR02-006

Enabling device 'y' (Decorative lights) does not contribute to task success, as observed in three cases (R09, R11, R20) where it was enabled with a reward of 0 and the final on-list still failed to meet requirements. The required devices depend on attributes like training status, group size, and breakout groups, but 'y' is never part of the successful on-list. In all cases, enabling 'y' consumed a turn without earning a reward, indicating it is not required under any of the observed conditions.

## MR02-007

The immediate reward for enabling Main lighting (a) is 1 if any of the five attributes (presentation, remote_attendees, training, large_meeting, or breakout_groups) is true. This rule aligns with the errors where enabling 'a' was expected to be correct even when only training, remote_attendees, or large_meeting was present, not solely large_meeting or presentation as initially described. The policy allows devices to be required based on any one of the attributes, not limited to two, and the examples confirm that 'a' is needed when any of these conditions are met.

## MR02-008

The L1 skill involves recognizing that enabling device 'b' (Door occupancy sign) is rewarded when the request includes remote attendees, training sessions, breakout groups, or a large group. Historical data shows that 'b' was expected to be correct in scenarios with any of these factors, even if others were absent. For example, breakout groups (R09, R10, R12, R18) or large groups (R11, R16) triggered a reward of 1. However, predictions were inconsistent, suggesting the rule may not be universally reliable. The key condition is the presence of at least one of these four attributes, which correlates with the expected reward in most observed cases.

## MR02-009

Enabling the projector (device `c`) is required whenever a presentation is planned, as evidenced by consistent rewards across 11 cases where `c` was enabled in requests mentioning presentations. This holds regardless of group size, remote attendance, training status, or breakout groups. The absence of `c` in the final on-list always results in failure, as seen in cases like R01 and R07. However, task success may also depend on additional context-specific devices (e.g., video conferencing `d`, whiteboard `f`) and configurations, as seen in cases where enabling only `c` led to partial success or failure. The projector's requirement is independent of other attributes but strictly conditional on the presence of a presentation. The one uncertain case (cross_feedback) involves no presentation, making the projector's requirement untestable and not contradicting the skill's claim.

## MR02-010

Enabling the Video conferencing terminal (d) is critical when remote attendees are present, as seen in 10 out of 11 cases where it was successfully enabled. However, task success also depends on additional devices like Shared whiteboard link (f) for training sessions with breakout groups (R02) or Main lighting (a) and others based on group size and presentation needs. The presence of remote attendees consistently triggers device d, but incomplete setups (e.g., R07, R16, R19) show that other attributes like training, breakout groups, or presentation requirements may necessitate additional devices not always enabled, leading to task failure even when d is active.

## MR02-011

The L1 skill involves recognizing that enabling device 'e' (Lectern amplification) is required when the request includes a training session or a presentation, regardless of other attributes like remote attendance or breakout groups. This is evident from cases where 'e' was rewarded (e.g., R04, R06, R08) when paired with other devices, but success depended on the exact set of required devices as per the policy. Patterns show that 'e' is necessary for training or presentation scenarios, but only when the policy explicitly links it to those conditions, not merely based on the device name. The skill also requires avoiding assumptions about device necessity based on attribute names alone, as seen in failed episodes where extra or missing devices (e.g., 'x' in R01) led to task failure despite partial correctness.

## MR02-012

Device 'f' (Shared whiteboard link) is required when breakout_groups is true and remote_attendees is true. All historical cases where 'f' was successfully enabled involved scenarios with remote attendees and breakout groups, regardless of other attributes like presentation or training status. The presence of both remote attendance and breakout groups triggers the necessity of 'f' for collaboration, even if other devices (e.g., projector, lectern amplification) may also be required for task success. This aligns with the catalog's purpose of 'f' as a shared whiteboard link, which facilitates group work during remote and split-group sessions.
