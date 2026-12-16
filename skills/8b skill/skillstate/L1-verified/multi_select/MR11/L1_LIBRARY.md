# L1 Skill Library

## MR11-001

The L1 skill involves enabling devices based on specific attributes: training sessions require video conferencing (d) and lectern amplification (e), large groups necessitate additional devices like decorative lights (y), and breakout groups may need a shared whiteboard link (f). However, the exact device set depends on attribute combinations, as evidenced by failed episodes where critical devices were omitted despite partial enablements (e.g., R11 missed d/e for training, R19 lacked f for breakout groups). The process prioritizes incremental device activation, with final readiness confirmed via 'ready()' only after all required devices are enabled, as seen in the partial success of R19 (enabling d/e/y) versus R11's incomplete setup (a/b/c/f/x).

## MR11-002

The L1 skill involves enabling the video conferencing terminal (d) when remote_attendees is true or presentation is true, overriding prior claims that training sessions (training) require d without a presentation. The projector (c) is enabled for large_meeting with presentation. Breakout_groups necessitates shared_whiteboard_link (f). Training requires lectern_amplification (e). Main_lighting (a) and decorative_lights (y) are always enabled. The reward for enabling d depends on remote_attendees or presentation, not training alone, as evidenced by counterexamples where d was rewarded with remote_attendees true (no presentation) or in non-training contexts with presentations. Training's prior requirement for d without presentation is invalid, as shown by rewards given for d with remote_attendees true and no presentation. The reward for d is 1 when remote_attendees or presentation is true, 0 otherwise.

## MR11-003

The L1 skill involves enabling devices based on specific attributes: 'a' (Main lighting) and 'b' (Door occupancy sign) are always on. 'f' (Shared whiteboard link) is always enabled. 'c' (Projector) activates for presentations. 'd' (Video conferencing terminal) and 'x' (Background music) are needed when remote_attendees is true. 'y' (Decorative lights) is on for large_meeting. 'e' (Lectern amplification) is not exclusively tied to training sessions, as counterexamples show it may be enabled in other contexts (e.g., regular meetings with breakout groups). These patterns are derived from observed cases where devices were consistently enabled under these conditions, with 'e' requiring further refinement due to contradictions in the evidence.

## MR11-004

The Shared whiteboard link (device 'f') is enabled in scenarios involving a presentation, training, or remote attendees, but its activation is not strictly tied to any single attribute. However, the reward for enabling 'f' is inconsistent, sometimes granted without clear conditions. While training and presentation often correlate with 'f' being enabled, counterexamples show it can be activated independently. Thus, 'f' is not definitively required by any specific attribute alone, and its inclusion remains context-dependent with uncertain rules. The reward for enabling 'f' varies, indicating no clear, consistent condition for its activation. The presence of multiple attributes (training, remote_attendees, presentation) may influence its inclusion, but no definitive pattern holds across all cases.

## MR11-005

The immediate reward is 0 because enabling device x (background music) is unnecessary. The attributes indicate a training session with a presentation, large group, and no remote attendees or breakout groups. According to the policy, background music (x) is optional and not required by any of the specified conditions. Since the action involves enabling an unnecessary device, the reward for this step is 0.

## MR11-006

The reward is 0 when enabling decorative lights (y) in cases where it is not required, as observed in historical records. The initial skill's rule incorrectly assumed y was always on, but examples like R08, R13, and R19 show that y was deemed unnecessary. This suggests y is not universally required, and its activation must align with specific conditions not explicitly stated in the original rule. The reward depends on whether y is actually needed based on the request attributes, not a blanket assumption. Thus, enabling y without confirming its necessity results in a reward of 0.

## MR11-007

The L1 skill involves enabling device 'a' (Main lighting) as the first action in all scenarios, as it is consistently required across all cases regardless of group size, remote attendance, training status, or presentation needs. This device is always activated to ensure foundational lighting is available, even when other devices vary based on specific conditions like breakout groups or video conferencing needs.

## MR11-008

The Door occupancy sign (device 'b') is required when there are remote attendees (remote_attendees = true) or when the session is a training session (training = true). This is based on historical cases where these conditions were met, and 'b' was consistently enabled as part of the required setup. The device is not required for regular meetings without remote attendees or training sessions.

## MR11-009

The projector (device 'c') is required whenever a presentation is planned, regardless of other attributes. This is evidenced by all successful cases where 'c' was enabled, which consistently included a presentation in the request. The cross_feedback example, where 'c' was enabled without a presentation and received a 0 reward, confirms that the projector is only required when a presentation is explicitly planned.

## MR11-010

The Video conferencing terminal (device 'd') is required whenever remote attendees are present, regardless of other factors like training sessions, presentations, or group size. This is evidenced by multiple cases where 'd' was enabled in scenarios with remote participants (R02, R03, R04, R06, R18, R19, R20), and it was consistently part of the successful final on-list when remote_attendees was true. While other attributes like presentation or breakout groups sometimes influenced device selection, the presence of remote attendees directly triggered 'd' in all observed cases.

## MR11-011

Device 'e' (Lectern amplification) is required for training sessions that include a presentation, regardless of group size or remote attendance. It is consistently rewarded (reward=1) in cases where both 'training' and 'presentation' are true, such as R01 and R15. However, it is not required when presentations are absent, even in training sessions (e.g., R02, R19, R20), and enabling it in such cases yields reward=0. The skill generalizes that 'e' depends solely on the conjunction of 'training' and 'presentation' being true, with no dependency on remote attendance or group size. Cross-feedback examples confirm this, as enabling 'e' in a training session without a presentation (R21) results in reward=0, contradicting claims of broader applicability.

## MR11-012

The Shared whiteboard link (device 'f') is required whenever breakout groups are planned. This is evidenced by multiple cases where breakout_groups was true, and enabling 'f' contributed to successful task completion. Across all instances, 'f' was consistently enabled when breakout groups were anticipated, aligning with the policy that devices are enabled based on specific attributes. No other attributes (e.g., remote_attendees, training, or presentation) directly determined 'f's necessity, though breakout_groups was the sole consistent trigger across all successful and failed episodes where 'f' was enabled.
