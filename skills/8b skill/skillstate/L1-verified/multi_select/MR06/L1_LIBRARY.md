# L1 Skill Library

## MR06-001

The L1 skill involves enabling devices based on specific attributes: **main lighting (a)** and **door occupancy sign (b)** are always required. **Projector (c)** is needed when there is a **presentation**, regardless of remote attendees or training status. **Video conferencing terminal (d)** is required when there are **remote attendees**, irrespective of presentation or training. **Shared whiteboard link (f)** is required for **breakout groups**. **Lectern amplification (e)** and **decorative lights (y)** are inconsistently enabled and not universally required. The final setup must include exactly the required devices; adding extra (e.g., **y**) or missing key devices (e.g., **f** in breakout scenarios) leads to task failure. The policy emphasizes that device necessity depends on at most two attributes, not direct assumptions from labels. Counterexamples show that **projector (c)** is rewarded for presentations with or without remote attendees, and **video conferencing terminal (d)** is enabled with remote attendees regardless of presentation. The reward for **c** and **d** depends solely on their respective conditions, not on training status or group size. The policy does not require **e** or **y** unless explicitly tied to other attributes, and their activation remains uncertain based on available evidence.

## MR06-002

The L1 skill involves enabling the video conferencing terminal (d) when remote_attendees is true. The reward for enabling d is 1 if remote_attendees is true, and 0 otherwise. Counterexamples confirm that d can be enabled with remote_attendees alone, even without presentation or large_meeting. The policy requires enabling d based on remote_attendees, with no other attributes directly influencing the reward. Task success depends on complete device sets, as seen in failed episodes where required devices were not fully enabled. The reward for enabling d is 1 when remote_attendees is true, and 0 otherwise.

## MR06-003

The L1 skill involves selecting devices based on specific attribute combinations. 'a' (Main lighting) is always enabled. 'c' (Projector) is required for presentations (presentation=true). 'd' (Video conferencing terminal) is required for remote_attendees=true. 'f' (Shared whiteboard link) is required for breakout_groups=true. 'x' (Background music) is required for large_meeting=true. 'e' (Lectern amplification) is required for training sessions (training=true), regardless of presentation. Devices must be enabled sequentially, and the final 'ready' call confirms the correct set, ensuring all required devices are on and no extras are included. Contradictions arise when 'e' is enabled without training=true or when other devices are enabled without their corresponding conditions, as seen in counterexamples where rewards were given for incorrect device selections.

## MR06-004

The L1 skill involves enabling the shared whiteboard link (f) when there is a presentation or remote attendees, the video conferencing terminal (d) for remote attendees, the projector (c) for presentations, and the main lighting (a) always. The door occupancy sign (b) is enabled for large groups. However, evidence from counterexamples shows inconsistencies: enabling f was rewarded without presentation or remote attendees, and b was not always enabled for large groups. The reward for f appears unrelated to its conditions, suggesting the policy may not strictly enforce the initial claims. The exact conditions remain uncertain due to conflicting rewards and task_success failures.

## MR06-005

Enabling device 'x' (Background music) was attempted in all three cases, but the task failed in each, indicating it may not be required for success. The device was enabled alongside other devices like 'a' (Main lighting), 'b' (Door occupancy sign), and 'e' (Lectern amplification) in varying combinations, but the final on-list did not match the required devices. The failure suggests that 'x' is not a critical device for task success, and other devices may have been omitted or incorrectly included. The observed pattern shows no clear correlation between 'x' and task success, despite its consistent activation across different scenarios involving remote attendees, training sessions, or large groups.

## MR06-006

The immediate reward is 0 when enabling device 'y' (Decorative lights) based on the flawed assumption that 'presentation' or 'training' alone trigger its activation. Historical records (R03, R04, R18) contradict this rule, showing that 'y' was enabled despite these conditions but received a reward of 0, indicating the policy does not require 'y' for presentations or training sessions. The skill's logic fails to align with observed outcomes, rendering predictions unreliable without additional context.

## MR06-007

Main lighting (device 'a') is always enabled in all scenarios, as evidenced by its consistent activation across all cases where it was attempted. This suggests that the presence of Main lighting is a universal requirement, irrespective of other attributes like group size, remote attendance, or presentation plans. The reward for enabling 'a' was consistently positive (reward=1) in all instances, indicating its necessity in every booking setup. While other devices may depend on specific conditions, 'a' is perpetually required, aligning with the observed pattern of its activation in all historical episodes.

## MR06-008

The Door occupancy sign (device 'b') is required when remote_attendees is true. This is evidenced by multiple cases where enabling 'b' was part of successful outcomes when remote_attendees was true (e.g., R01, R02, R04, R05, R08, R11, R14, R15, R17, R18, R20), and task failures occurred when remote_attendees was false (e.g., R03, R06, R10, R19). The device is consistently enabled in scenarios with remote attendees, aligning with the policy that devices are required based on attributes, not names.

## MR06-009

The projector (device 'c') is required whenever a presentation is planned, regardless of other factors such as remote attendees, training sessions, or group size. This is evidenced by all successful enable_device calls for 'c' occurring in scenarios with a presentation, while cases without a presentation did not require 'c'. The presence of a presentation alone triggers the necessity of the projector, aligning with the fixed setup policy and observed outcomes across 11 cases.

## MR06-010

Device 'd' (Video conferencing terminal) is required when remote_attendees is true, as evidenced by its consistent enablement in all successful cases where remote participation is planned. This aligns with the policy of enabling devices based on the presence of remote attendees, regardless of other attributes like presentation or training. However, the cross_feedback example shows that enabling 'd' when remote_attendees is false results in a reward of 0, refuting the claim that 'd' is required solely when remote_attendees is true. The skill's note about additional dependencies remains unconfirmed, as no other cases contradict the primary pattern. The reward for enabling 'd' is consistently 1 when remote_attendees is true, but its necessity may depend on other factors not fully captured by the data.

## MR06-011

Device 'e' (Lectern amplification) is required only when training is true and either presentation or breakout_groups is true. Device 'd' (Video conferencing terminal) is required when remote_attendees is true. Device 'a' (Main lighting) is always enabled. Other devices depend on unspecified factors. The cross-feedback example confirms that 'e' is not required for presentations without training, validating the necessity of training as a condition. The reward for 'e' aligns with these conditions, while 'd' is consistently enabled for remote attendees. The setup must include 'a' as a baseline, 'd' for remote participation, and 'e' under specific training conditions. Final confirmation requires the on-list to match the required devices exactly.

## MR06-012

The Shared whiteboard link (device 'f') is required when breakout groups are present, regardless of training status. This is evidenced by multiple cases where 'f' was enabled in scenarios with breakout groups (e.g., in_bucket examples) and not enabled when breakout groups were absent (cross_feedback). Training sessions do not independently require 'f'. The presence of breakout groups alone triggers 'f' activation, while training sessions may or may not require it depending on other factors. No other device patterns were consistently observed across the bucket.
