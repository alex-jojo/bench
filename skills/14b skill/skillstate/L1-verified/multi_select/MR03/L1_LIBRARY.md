# L1 Skill Library

## MR03-001

Enabling the projector (device 'c') is associated with training sessions, as seen in cases R02 and R19 where training was true and the action earned 2 points, though task success remained false. In R18 (non-training), enabling 'c' earned 0 points. The projector was enabled in all three cases, but the required device set likely included other items (e.g., 'a', 'b', 'd', 'f', 'y', 'x') based on final on-lists in case outcomes. The action's reward correlated with training status (2 points for training, 0 for non-training), suggesting the projector is conditionally required for training sessions but not sufficient alone for task success.

## MR03-002

Enabling the video conferencing terminal (device `d`) in scenarios without remote attendees (`remote_attendees` = false) is not required, as evidenced by zero reward in both cases (R10 and R18). Despite being added to the `on` list, device `d` was not part of the successful final configuration, indicating it is unnecessary when no remote participants are present. This aligns with policy constraints where `d` is only required when `remote_attendees` is true, even if other attributes like `presentation` or `breakout_groups` are active.

## MR03-003

Enabling device 'e' (Lectern amplification) is sometimes rewarded but not always correct, as it depends on the scenario's attributes. In training sessions (e.g., R12, R17), 'e' was enabled with partial rewards, but task success required additional devices. In non-training scenarios (R14), enabling 'e' earned no reward, indicating it's not required. The skill involves recognizing that 'e' is conditionally necessary based on attributes like 'training' and 'presentation,' but success also depends on other devices being enabled according to the policy.

## MR03-004

In this bucket, enabling device 'f' (Shared whiteboard link) was attempted in both cases (R08 and R17), but only R17 received a reward of 1 for this action, suggesting it was required in the training session context (R17: small group, training, remote attendees) but not in the regular meeting with a presentation (R08: large group, no training). The initial requests differed in group size (large/small), training status, and presentation planning, which likely influenced device requirements. However, neither case achieved task success in their final ready() calls, indicating other devices were either missing or incorrectly enabled. The pattern shows that device 'f' may be conditionally required based on training status and group size, but further analysis of the full device catalog and policy is needed to confirm necessity.

## MR03-005

The L1 skill involves identifying required devices based on attributes like presentation, remote attendance, training, group size, and breakout groups. Historical data shows that enabling device 'x' (Background music) does not earn a reward, indicating it's not required. Devices 'e' (Lectern amplification) is consistently enabled, suggesting it is always required. Device 'c' (Projector) is present in 75% of cases with presentations, while 'd' (Video conferencing terminal) appears in cases with remote attendees. Device 'f' (Shared whiteboard link) is enabled in 75% of cases, including training sessions and breakout groups. However, task success remains false in all cases, implying missing devices like 'a' (Main lighting) or 'b' (Door occupancy sign) might be required under specific conditions (e.g., large groups). The policy requires evaluating each device against attributes, ensuring no assumptions are made beyond the evidence, and confirming the on-list matches exactly the required devices for the booking's context.

## MR03-006

Enabling device 'y' (Decorative lights) is not required in these scenarios, as it does not contribute to task success. In both cases, the action was taken but resulted in zero reward, indicating it was unnecessary. The final on-lists included 'y' but failed to meet the required device set, suggesting 'y' is not conditionally required based on attributes like training, remote attendance, or group size. The task outcomes (R17 and R18) show that enabling 'y' alone or in combination with other devices did not achieve success, highlighting that 'y' is not a critical component for the described conditions.

## MR03-007

The L1 skill incorrectly assumes Main lighting (device 'a') is required only for large meetings or breakout groups. However, errors show it is also needed for training sessions or presentations, even with small groups and no breakout sessions. The rule should instead trigger 'a' when presentation, training, or breakout groups are present, not just large_meeting. This explains the unexpected rewards in cases where training or presentations were included, overriding the initial conditions.

## MR03-008

The L1 skill involves recognizing that enabling device 'b' (Door occupancy sign) is required when any of the following conditions are met: large_meeting, presentation, training, or breakout_groups. This is supported by cases where 'b' was rewarded even in small groups with breakout groups (R14) or presentations (R15), despite the initial skill's focus on large groups. The contradiction in R14/step/5 shows that breakout_groups alone can necessitate 'b', while R15/step/1 confirms presentations also trigger its requirement, regardless of group size. The revised rule accounts for these scenarios, ensuring 'b' is enabled when any of these attributes are true, aligning with the observed rewards.

## MR03-009

The projector (c) is required only when a presentation is planned. Video conferencing terminal (d) is needed for remote attendees. Shared whiteboard link (f) is required for training or breakout groups. Main lighting (a) and door occupancy sign (b) are standard. Training sessions may need lectern amplification (e) or whiteboard (f). Large groups or breakout scenarios often include multiple devices. The final on-list must match the task's conditions for success.

## MR03-010

The Video conferencing terminal (d) is required when remote_attendees is true OR (training is true AND (breakout_groups OR presentation is true)). This is supported by cases where enabling 'd' earned a reward when either remote_attendees was true (e.g., examples 1,4,7,8,9,10,12,14,15,16) or training was true with breakout_groups/presentation (examples 2,3,5,6,11,13). Counterexamples where remote_attendees was false and training was false with breakout_groups/presentation (e.g., no such cases in the data) would contradict this rule, but none are present here.

## MR03-011

Device **e** (Lectern amplification) is required when a **presentation** is planned or during a **training** session, regardless of other factors like remote attendance or breakout groups. This is supported by cases where enabling **e** earned rewards and contributed to task success in scenarios involving presentations (e.g., R01, R05) or training (e.g., R04, R16). In cases without presentations or training, enabling **e** was either unnecessary (e.g., R09 failed despite **e** being enabled) or not rewarded, indicating it is conditionally required based on these two attributes.

## MR03-012

The L1 skill involves recognizing that enabling device 'f' (Shared whiteboard link) is required in training sessions, as evidenced by successful task completions in cases where the initial request included a training session (e.g., R02, R03, R04, R12, R13). In these scenarios, 'f' was consistently enabled and contributed to task success, while in non-training cases (e.g., R05, R10, R18), enabling 'f' alone or with other devices did not guarantee success, indicating that 'f' is specifically tied to training sessions rather than other attributes like presentations or breakout groups.
