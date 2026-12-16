# L1 Skill Library

## MR03-001

The L1 skill involves enabling the projector (device 'c') as a consistent action in training sessions with remote attendees, regardless of group size or breakout group needs. However, task success was not achieved in any case, suggesting that additional devices (e.g., video conferencing terminal 'd', lectern amplification 'e', or decorative lights 'y') may be required based on unobserved attributes like breakout group dynamics or large meeting size, even though these were not explicitly triggered in the provided examples.

## MR03-002

The L1 skill involves enabling the Video conferencing terminal (d) for all large meetings, along with Main lighting (a), Door occupancy sign (b), and Projector (c). When a presentation is planned, Lectern amplification (e) and Shared whiteboard link (f) are added, while Background music (x) is included if no presentation is planned. Breakout groups necessitate the Shared whiteboard link (f), and Decorative lights (y) replace Background music (x) when presentations are absent. These patterns are derived from observing two cases where large_meeting was true, with varying presentation and breakout_group attributes, and the required devices adjusted accordingly.

## MR03-003

For training sessions with remote attendees and presentations, enable the projector (c), video conferencing terminal (d), lectern amplification (e), and shared whiteboard link (f). Breakout groups require the shared whiteboard link (f). Background music (x) is not consistently required across cases and may be omitted. Devices are enabled based on the combination of training, remote attendance, and presentation attributes, with breakout groups adding the whiteboard link. The lectern amplification (e) is consistently enabled for training sessions regardless of other attributes.

## MR03-004

The L1 skill involves enabling the 'Shared whiteboard link' (f) as a consistent requirement across cases, particularly when remote attendees are present. For large meetings with presentations, devices like the projector (c) and lectern amplification (e) are added, while training sessions include decorative lights (y). The video conferencing terminal (d) is enabled for remote attendance, and main lighting (a) and door sign (b) are always included. Devices are selected based on attributes like remote_attendees and presentation, with 'f' receiving a reward in some cases but not others, indicating conditional necessity rather than universal requirement.

## MR03-005

In the observed cases, enabling device 'x' (Background music) was not part of the required devices for successful task completion. Across four scenarios, 'x' was added to the on-list but did not contribute to task success, indicating it is not required under the evaluated attributes (large_meeting, remote_attendees, training, presentation, breakout_groups). The skill identifies that 'x' is not a necessary device in these contexts, as its inclusion did not align with the final required device set for readiness.

## MR03-006

The L1 skill involves enabling the 'Decorative lights' (y) in all cases, alongside core devices like Main lighting (a), Door occupancy sign (b), Lectern amplification (e), and Shared whiteboard link (f) which are consistently required. For training sessions with remote attendees, the Video conferencing terminal (d) is added. In large meetings, the Projector (c) is enabled, though both c and d may appear together. Breakout groups and large meetings seem to influence the inclusion of c and d, while training and remote attendance trigger d. The skill requires systematic evaluation of attributes to determine device dependencies, ensuring all mandatory devices are enabled before confirming readiness.

## MR03-007

Device 'a' (Main lighting) is required when the meeting is large, when remote attendees are present, or when a presentation is planned. It is always enabled first in these scenarios, ensuring the room is properly lit for all attendees and presentation needs.

## MR03-008

The Door occupancy sign (b) is required when there is a training session, remote attendees, or a presentation. It is always enabled in these scenarios, ensuring the room's occupancy is indicated for all participants, whether in-person or remote, and during presentations or training sessions.

## MR03-009

The projector (device 'c') is required whenever a presentation is planned, as evidenced by all cases where 'presentation' is true in the request. This is supported by the consistent reward of 1 for enabling device 'c' in every instance where a presentation was mentioned, indicating it is a mandatory device for meetings with presentations, regardless of other attributes like group size or remote attendance.

## MR03-010

The Video conferencing terminal (device 'd') is enabled when there are remote attendees or when a presentation is planned and breakout groups are formed. This is supported by cases where remote_attendees is true (e.g., R02, R05, R08, R11, R15, R20) and cases with presentations and breakout groups (e.g., R03, R06, R08, R13, R15, R16), all of which successfully enabled 'd'. However, 'd' is not required when there are no remote attendees and no presentation with breakout groups (e.g., R07, R09, R17, R19), where enabling 'd' led to task failure. The policy prioritizes remote attendance and presentation-breakout group combinations as triggers for 'd' activation.

## MR03-011

Device 'e' (Lectern amplification) is required when the group is large and either a presentation is planned or breakout groups are present. This pattern is consistent across all successful enable_device actions for 'e', where large_meeting is true and either presentation is true or breakout_groups is true. The device is not required in smaller groups or when neither a presentation nor breakout groups are planned.

## MR03-012

Enable the Shared whiteboard link (device f) whenever breakout groups are planned, as it is consistently required across all cases where breakout groups are present, regardless of other attributes like group size, remote attendance, or training status.
