# L1 Skill Library

## MR10-001

The L1 skill involves enabling the projector (device 'c') when a training session or presentation is required, as both cases (R03 and R19) included this action. However, task success depends on additional devices based on attributes like remote attendance and breakout groups. In R03 (small group, remote attendees, training, presentation, breakout groups), the projector was enabled alongside the video conferencing terminal ('d') and whiteboard link ('f'), while in R19 (large group, in-person, no training, no presentation, breakout groups), the projector was added to the door sign ('b') and whiteboard link ('f'). Despite these steps, both cases failed to achieve task success, indicating that the required device set depends on combinations of attributes (e.g., training, remote_attendees, breakout_groups) and that missing or incorrect devices (e.g., 'd' in R19) lead to failure. The skill generalizes that enabling 'c' is part of the process but not sufficient on its own, requiring contextual adjustments based on the meeting's attributes.

## MR10-002

The L1 skill requires enabling the Video Conferencing Terminal (d) when remote_attendees is true, presentation is true, or training is true. However, exceptions exist where 'd' is enabled without clear justification, indicating ambiguity. Large meetings may require additional devices like 'e' (lectern amplification) or 'x' (background music), but 'd' remains essential for remote participation, presentations, or training sessions. Small groups without these factors may rely on basic setups (lighting 'a', door sign 'b'), but 'd' is not required unless specified. The process emphasizes incremental activation, with the final ready() call confirming the complete set based on contextual factors like remote participation, presentation needs, or training sessions. However, contradictions arise when 'd' is enabled without clear justification, such as in cases with breakout groups or large meetings without explicit rules, highlighting uncertainty in its universal applicability.

## MR10-003

The L1 skill identifies required devices based on booking attributes. Main lighting (a) and door occupancy sign (b) are always enabled. Projector (c) and lectern amplification (e) are required for presentations, but exceptions exist. Video conferencing terminal (d) is needed for remote attendees or breakout groups. Background music (x) and decorative lights (y) are optional. These patterns align with majority evidence, but contradictions show uncertainties in 'e' activation without presentations and 'c' activation without presentations. Counterexamples indicate inconsistent enforcement of rules, leaving some conditions unverified. The primary conditions remain valid based on observed device enablements, with 'a' and 'b' consistently on, 'd' linked to remote attendance or breakout groups, and 'c'/'e' tied to presentations with exceptions noted. Reward discrepancies suggest partial validity of claims but do not invalidate core patterns. Uncertainties persist in edge cases not fully observed. Counts: consistent=1, contradicted=2, unknown=0. Cross feedback highlights reward inconsistencies without fully invalidating core rules. Final conditions: a, b always on; d for remote or breakout; c/e for presentations with exceptions. Reward 1 for valid enables, 0 for invalid or repeated calls. Status: open. Calls left: 12. On: [].

## MR10-004

The L1 skill for this bucket involves selecting devices based on attribute interactions. Training sessions (training=true) require the projector (c) for presentations and the video conferencing terminal (d) for remote attendees. Breakout groups (breakout_groups=true) may require the shared whiteboard link (f), but this is context-dependent. The reward for enabling 'f' in R16 (training, remote attendees, presentation) was 0, indicating it was not required despite training and remote attendees. In contrast, enabling 'f' in R19 (regular meeting, breakout groups) was rewarded, showing breakout groups alone may suffice. The final on-list for R16 included 'f' but failed, suggesting missing devices like 'c' and 'd'. Thus, training with remote attendees and presentation requires 'c' and 'd', while 'f' is conditionally required only with breakout groups. The skill emphasizes that device necessity depends on overlapping attributes, with no single attribute dictating necessity.

## MR10-005

The reward is 0 when enabling device x (background music) without meeting its tied conditions. Since x isn't consistently linked to attributes like remote_attendees, presentation, or breakout_groups, enabling it unnecessarily results in a 0 reward. The policy lacks explicit rules for x, making its activation without contextual justification invalid. Both errors show x being enabled in scenarios where it isn't required, confirming the 0 reward for such actions.

## MR10-006

The immediate reward is 0 when enabling device 'y' (decorative lights) in scenarios where the request does not meet the conditions requiring 'y'. Specifically, 'y' is not required when there is a presentation and no breakout groups, as indicated by the error where enabling 'y' in such a scenario resulted in expected reward 0. The reward is 1 only if 'y' is enabled and the conditions mandating its use are explicitly satisfied, but this case contradicts that, leading to a reward of 0.

## MR10-007

The L1 skill for this bucket involves enabling the Main lighting (device 'a') as a mandatory device for all bookings. Additional devices are conditionally required based on specific attributes: the Video conferencing terminal (d) is enabled when remote attendees are present, the Projector (c) and Lectern amplification (e) are required for presentations, and the Door occupancy sign (b) is needed for large groups. Training sessions may also require the Shared whiteboard link (f) when breakout groups are involved. These patterns are derived from observed successful outcomes across varying meeting configurations, ensuring devices align with the room's setup policy based on the specified attributes.

## MR10-008

The Door occupancy sign (device 'b') is required when there are remote attendees (remote_attendees = true) or when the group is large (large_meeting = true). This is evidenced by 12 out of 19 cases where 'b' was enabled alongside other devices in scenarios with remote attendees or large groups, leading to successful outcomes. Conversely, cases without remote attendees or small groups (e.g., R05) showed failures when 'b' was enabled, indicating it is not required in those contexts. The device is consistently enabled in scenarios requiring it, aligning with the fixed setup policy based on these two attributes.

## MR10-009

Enable the projector (device 'c') when a presentation is planned, as it was consistently rewarded (1) in all cases with a presentation, regardless of group size, remote attendance, or training status. However, a single counterexample showed a reward of 0 for enabling 'c' in a presentation case with breakout groups, suggesting breakout groups may override this need. This remains uncertain due to limited data, so the rule applies to presentations alone unless explicitly contradicted by breakout groups.

## MR10-010

The Video conferencing terminal (device 'd') is required when remote attendees are present. It is also enabled in training sessions, particularly when breakout groups are involved, even without remote attendees. The primary condition for enabling 'd' is the presence of remote participants, with training sessions and breakout groups acting as secondary factors. Across all cases, 'd' was consistently enabled when remote_attendees was true, and in some instances where training was true and breakout groups were split, 'd' was enabled regardless of remote_attendees status. This suggests that 'd' is primarily driven by remote attendance, with training and breakout groups adding additional context for its necessity.

## MR10-011

For training sessions, the Lectern amplification (e) is always required. Additional devices are enabled based on specific attributes: if a presentation is planned, the Projector (c) is needed; if remote attendees are present, the Video conferencing terminal (d) is required; and for large groups, Main lighting (a) and Door occupancy sign (b) are activated. Breakout groups (f) and Decorative lights (y) are not used in this context. The fixed setup ensures devices are enabled according to these conditions, with 'e' as a mandatory component for all training bookings.

## MR10-012

The required devices are Main lighting (a) always. Video conferencing terminal (d) is required when remote_attendees or breakout_groups is true. Shared whiteboard link (f) is required only when both presentation and breakout_groups are true, or when remote_attendees and breakout_groups are true. Door occupancy sign (b) is enabled for small groups with a presentation. Projector (c) and Background music (x) are required when presentation is true and either remote_attendees or breakout_groups is true. This aligns with four consistent cases and resolves two counterexamples by specifying breakout_groups as a necessary condition for f and c/x, and clarifying that b depends on group size and presentation. Rewards for f are 1 when breakout_groups is true and 0 otherwise, while d is consistently enabled with remote_attendees or breakout_groups.
