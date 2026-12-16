# L1 Skill Library

## MR06-001

The L1 skill involves enabling devices based on specific attributes: **main lighting (a)** and **door occupancy sign (b)** are always required. For **training sessions** with **remote attendees**, **projector (c)** and **video conferencing terminal (d)** are needed. **Breakout groups** require the **shared whiteboard link (f)**. Devices like **lectern amplification (e)** and **decorative lights (y)** are inconsistently enabled, suggesting they are not universally required. The final setup must include exactly the required devices; adding extra (e.g., **y**) or missing key devices (e.g., **f** in breakout scenarios) leads to task failure. The policy emphasizes that device necessity depends on at most two attributes, not direct assumptions from labels.

## MR06-002

The L1 skill involves enabling the video conferencing terminal (d) when a presentation is planned or the group is large, as evidenced by cases R03, R12, and R18. For large meetings, additional devices like main lighting (a), door occupancy sign (b), and decorative lights (y) are consistently enabled. Breakout groups require the shared whiteboard link (f), while training sessions necessitate lectern amplification (e). The policy mandates enabling devices based on at most two attributes, with d often linked to presentation or large_meeting. However, task success depends on complete device sets, as seen in failed episodes where required devices were not fully enabled.

## MR06-003

The L1 skill involves selecting devices based on specific attribute combinations. For instance, 'c' (Projector) and 'e' (Lectern amplification) are required for presentations (presentation=true), 'd' (Video conferencing terminal) for remote attendees (remote_attendees=true), 'f' (Shared whiteboard link) for breakout groups (breakout_groups=true), and 'x' (Background music) for large meetings (large_meeting=true). 'a' (Main lighting) is always enabled. Devices must be enabled sequentially, and the final 'ready' call confirms the correct set, ensuring all required devices are on and no extras are included. Missing or extra devices cause failure, as seen in cases R09 and R12 where incomplete device sets led to task_success=false.

## MR06-004

The L1 skill involves enabling the shared whiteboard link (f) when there is a presentation or remote attendees, the video conferencing terminal (d) for remote attendees, the projector (c) for presentations, and the main lighting (a) always. The door occupancy sign (b) is enabled for large groups. Evidence from cases R09, R10, and R20 shows that f is consistently added for remote attendees or presentations, d for remote attendees, c for presentations, a always, and b for large groups. However, task_success was false in all cases, indicating potential discrepancies in device requirements based on the fixed setup policy.

## MR06-005

Enabling device 'x' (Background music) was attempted in all three cases, but the task failed in each, indicating it may not be required for success. The device was enabled alongside other devices like 'a' (Main lighting), 'b' (Door occupancy sign), and 'e' (Lectern amplification) in varying combinations, but the final on-list did not match the required devices. The failure suggests that 'x' is not a critical device for task success, and other devices may have been omitted or incorrectly included. The observed pattern shows no clear correlation between 'x' and task success, despite its consistent activation across different scenarios involving remote attendees, training sessions, or large groups.

## MR06-006

Enable the Decorative lights (device 'y') when a presentation is planned or a training session is scheduled, regardless of group size or breakout groups. This pattern is consistent across cases where 'y' was enabled, including scenarios with a presentation (R03, R18) or training (R04), indicating that these attributes are the primary triggers for its activation.

## MR06-007

Main lighting (device 'a') is always enabled in all scenarios, as evidenced by its consistent activation across all cases where it was attempted. This suggests that the presence of Main lighting is a universal requirement, irrespective of other attributes like group size, remote attendance, or presentation plans. The reward for enabling 'a' was consistently positive (reward=1) in all instances, indicating its necessity in every booking setup. While other devices may depend on specific conditions, 'a' is perpetually required, aligning with the observed pattern of its activation in all historical episodes.

## MR06-008

The Door occupancy sign (device 'b') is required when remote_attendees is true. This is evidenced by multiple cases where enabling 'b' was part of successful outcomes when remote_attendees was true (e.g., R01, R02, R04, R05, R08, R11, R14, R15, R17, R18, R20), and task failures occurred when remote_attendees was false (e.g., R03, R06, R10, R19). The device is consistently enabled in scenarios with remote attendees, aligning with the policy that devices are required based on attributes, not names.

## MR06-009

The projector (device 'c') is required whenever a presentation is planned, regardless of other factors such as remote attendees, training sessions, or group size. This is evidenced by all successful enable_device calls for 'c' occurring in scenarios with a presentation, while cases without a presentation did not require 'c'. The presence of a presentation alone triggers the necessity of the projector, aligning with the fixed setup policy and observed outcomes across 11 cases.

## MR06-010

Device 'd' (Video conferencing terminal) is required when remote_attendees is true, as evidenced by its consistent enablement in all successful cases where remote participation is planned. This aligns with the policy of enabling devices based on the presence of remote attendees, regardless of other attributes like presentation or training. However, cases with remote_attendees and no presentation or training (e.g., R04) sometimes fail, indicating additional dependencies not fully captured by this pattern. The device is always enabled when remote_attendees is true, but its necessity may also depend on the presence of a presentation or training session, though this relationship is less consistently supported across the data.

## MR06-011

Device 'e' (Lectern amplification) is required when there is a presentation or breakout groups. Device 'd' (Video conferencing terminal) is required when remote attendees are present. Device 'a' (Main lighting) is always enabled. Other devices like 'c' (Projector) and 'f' (Shared whiteboard link) may be required based on additional factors like training sessions or presentation needs. The setup must include 'e' for training sessions with presentations or breakout groups, 'd' for remote participation, and 'a' as a baseline. Final confirmation requires the on-list to match the required devices exactly, with no extras or omissions.

## MR06-012

The Shared whiteboard link (device 'f') is required when breakout groups are present or when a training session is planned. This is evidenced by multiple cases where 'f' was enabled in scenarios with breakout groups (e.g., R02, R15) and training sessions (e.g., R06, R16). However, 'f' was not enabled in cases without these conditions, such as R05 (no training, no presentation, but breakout groups present) and R12 (no training, no presentation, but breakout groups present). The presence of breakout groups alone appears to trigger 'f' activation, while training sessions also require it. No other device patterns were consistently observed across the bucket.
