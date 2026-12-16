# L1 Skill Library

## MR03-001

The projector 'c' is not reliably enabled based on consistent conditions. While it was sometimes rewarded in training sessions with remote attendees, it was also enabled in non-training contexts or without remote attendees, contradicting the initial claim. Task success remained unachieved across examples, suggesting other devices (e.g., 'd', 'e', or 'y') may be required depending on factors like breakout groups or meeting size. However, the lack of consistent triggers and conflicting rewards leaves the exact conditions and reward structure uncertain, with no reliable rule governing 'c' activation.

## MR03-002

The L1 skill involves enabling Video conferencing terminal (d) when remote_attendees is true, alongside Main lighting (a), Door occupancy sign (b), and Projector (c). Lectern amplification (e) and Shared whiteboard link (f) are added for presentations, while Background music (x) is replaced by Decorative lights (y) when no presentation is planned. Breakout groups require Shared whiteboard link (f). These patterns are derived from observing cases where remote_attendees=true, overriding the previous large_meeting assumption due to counterexamples showing d was enabled for small groups with remote attendees. The original rule linking d to large_meeting was invalid, as evidenced by multiple counterexamples where d was rewarded despite large_meeting=false.

## MR03-003

For training sessions with remote attendees and presentations, enable projector (c), video conferencing terminal (d), shared whiteboard link (f), and lectern amplification (e). Breakout groups require f. Background music (x) is not consistently required. Lectern amplification (e) is enabled for presentations and remote attendees regardless of training status. The shared whiteboard link (f) is required for breakout groups and training sessions with presentations. Devices are enabled based on training, remote attendance, and presentation attributes, with breakout groups adding f. The lectern amplification (e) is consistently enabled for presentations and remote attendees, not exclusively for training sessions.

## MR03-004

The L1 skill involves enabling the 'Shared whiteboard link' (f) as a consistent requirement across cases, particularly when remote attendees are present. For large meetings with presentations, devices like the projector (c) and lectern amplification (e) are added, while training sessions include decorative lights (y). The video conferencing terminal (d) is enabled for remote attendance, and main lighting (a) and door sign (b) are always included. Devices are selected based on attributes like remote_attendees and presentation, with 'f' receiving a reward in some cases but not others, indicating conditional necessity rather than universal requirement.

## MR03-005

In the observed cases, enabling device 'x' (Background music) was not part of the required devices for successful task completion. Across four scenarios, 'x' was added to the on-list but did not contribute to task success, indicating it is not required under the evaluated attributes (large_meeting, remote_attendees, training, presentation, breakout_groups). The skill identifies that 'x' is not a necessary device in these contexts, as its inclusion did not align with the final required device set for readiness.

## MR03-006

The L1 skill incorrectly assumes 'Decorative lights' (y) is always required, but historical data shows enabling y when it's not part of the required devices yields reward 0. The skill's rule fails to account for scenarios where y is unnecessary, leading to contradictions. The correct rule should condition y's activation on specific attributes, not as a universal requirement. Predicting reward 1 for enabling y in these cases was wrong, as the actual reward was 0. The skill needs to systematically evaluate attributes to determine device dependencies, ensuring only required devices are enabled.

## MR03-007

Device 'a' (Main lighting) is required when the meeting is large, when remote attendees are present, when a presentation is planned, or when a training session is scheduled. It is always enabled first in these scenarios to ensure proper lighting for all attendees and activities. The initial rule omitted training sessions, leading to incorrect predictions in cases where lighting was necessary despite the absence of other conditions.

## MR03-008

The Door occupancy sign (b) is required when there is a training session, remote attendees, or a presentation. It is always enabled in these scenarios, ensuring the room's occupancy is indicated for all participants, whether in-person or remote, and during presentations or training sessions.

## MR03-009

The projector (device 'c') is required if and only if a presentation is planned, as evidenced by the consistent reward of 1 for enabling device 'c' in all cases where 'presentation' is true, and a reward of 0 when 'presentation' is false. This holds regardless of other attributes like group size, remote attendance, or breakout groups. The cross-feedback example where 'presentation' is explicitly false confirms the projector is unnecessary in such cases, validating the direct dependency on the 'presentation' condition.

## MR03-010

The Video conferencing terminal (device 'd') is enabled when remote_attendees is true, or when training is true and both presentation and breakout_groups are true. This is supported by cases where remote_attendees is true (e.g., R02, R05, R08, R11, R15, R20) and cases with training, presentation, and breakout groups (e.g., R03, R06, R08, R13, R15, R16), all of which successfully enabled 'd'. However, 'd' is not required when there are no remote attendees and the session is not a training session (e.g., cross_feedback example), where enabling 'd' led to task failure. The policy prioritizes remote attendance and training sessions with presentation-breakout group combinations as triggers for 'd' activation. The counterexample (R17) shows that without remote attendees and without training, 'd' is not required even with presentation and breakout groups. The reward for enabling 'd' depends on these specific conditions, not on presentation or breakout groups alone. The original rule was incomplete as it omitted the training session requirement and incorrectly assumed presentation-breakout groups alone would trigger 'd' without considering the training context.

## MR03-011

Device 'e' (Lectern amplification) is required when the group is large (large_meeting is true) and either a presentation is planned or breakout groups are present. This pattern is supported by 9 successful enable_device actions where large_meeting is true and (presentation or breakout_groups) is true, with rewards of 1. The two contradicted cases involve scenarios where large_meeting is true but the reward is 0, possibly due to other unobserved factors. The counterexample with a small group (large_meeting false) and breakout_groups true, yielding a reward of 0, aligns with the rule. The condition remains consistent with the evidence, and no exceptions are supported by the data.

## MR03-012

Enable the Shared whiteboard link (device f) whenever breakout groups are planned, as it is consistently required across all cases where breakout groups are present, regardless of other attributes like group size, remote attendance, or training status.
