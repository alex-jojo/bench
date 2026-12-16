# L1 Skill Library

## MR11-001

The L1 skill involves enabling devices based on specific attributes: training sessions require video conferencing (d) and lectern amplification (e), large groups necessitate additional devices like decorative lights (y), and breakout groups may need a shared whiteboard link (f). However, the exact device set depends on attribute combinations, as evidenced by failed episodes where critical devices were omitted despite partial enablements (e.g., R11 missed d/e for training, R19 lacked f for breakout groups). The process prioritizes incremental device activation, with final readiness confirmed via 'ready()' only after all required devices are enabled, as seen in the partial success of R19 (enabling d/e/y) versus R11's incomplete setup (a/b/c/f/x).

## MR11-002

The L1 skill involves enabling the video conferencing terminal (d) when a presentation is planned (R17) and for training sessions (R08), despite no presentation, indicating it may be contextually required. The projector (c) is enabled for large meetings with presentations. Breakout groups (R08) necessitate the shared whiteboard link (f), while training sessions require lectern amplification (e). Main lighting (a) and decorative lights (y) are consistently enabled, suggesting baseline requirements. However, enabling d in R08 without a presentation resulted in a zero reward, indicating it is not universally required, highlighting attribute-specific dependencies.

## MR11-003

The L1 skill involves enabling devices based on specific attributes: 'a' (Main lighting) and 'b' (Door occupancy sign) are always on. 'f' (Shared whiteboard link) is always enabled. 'e' (Lectern amplification) is required for training sessions. 'd' (Video conferencing terminal) is needed when remote_attendees is true. 'c' (Projector) activates for presentations. 'y' (Decorative lights) is on for large_meeting, while 'x' (Background music) is enabled when remote_attendees is true. These patterns are derived from observed cases where devices were consistently enabled under these conditions.

## MR11-004

When a training session is requested with remote attendees and a presentation, the Shared whiteboard link (device 'f') is consistently enabled as part of the required devices. However, the final setup often includes additional devices like the Video conferencing terminal ('d') and Projector ('c'), indicating that multiple attributes (training, remote_attendees, presentation) collectively determine the full device set. Enabling 'f' alone does not guarantee task success, as other devices are required based on the specific combination of attributes, but 'f' is always included in the on-list when these conditions are met.

## MR11-005

The L1 skill involves enabling devices based on specific attributes: main lighting (a) and door occupancy sign (b) are always on. The projector (c) is required for presentations or training sessions. The video conferencing terminal (d) is needed when remote attendees are present. Lectern amplification (e) is required for training sessions. The shared whiteboard link (f) is enabled for breakout groups. Background music (x) is added in some cases but not universally required. Devices are enabled one at a time, with the final 'ready()' call confirming the correct set based on the attributes, though task success depends on precise alignment with the policy's conditional requirements.

## MR11-006

The L1 skill involves enabling devices based on specific attributes: the video conferencing terminal (d) is required when remote attendees are present, the projector (c) for presentations, the whiteboard link (f) and lectern amplification (e) for training sessions, and decorative lights (y) are always on. Main lighting (a) and door occupancy sign (b) are consistently enabled across all cases. These patterns are supported by the observed cases (R08, R13, R19), where devices align with the described attributes, such as enabling d for remote attendance and c for presentations, while y, a, and b are universally included. Training sessions (R08, R19) require e and f, and breakout groups in R08 necessitate d despite no presentation, indicating additional context-driven dependencies.

## MR11-007

The L1 skill involves enabling device 'a' (Main lighting) as the first action in all scenarios, as it is consistently required across all cases regardless of group size, remote attendance, training status, or presentation needs. This device is always activated to ensure foundational lighting is available, even when other devices vary based on specific conditions like breakout groups or video conferencing needs.

## MR11-008

The Door occupancy sign (device 'b') is required when there are remote attendees (remote_attendees = true) or when the session is a training session (training = true). This is based on historical cases where these conditions were met, and 'b' was consistently enabled as part of the required setup. The device is not required for regular meetings without remote attendees or training sessions.

## MR11-009

The projector (device 'c') is required whenever a presentation is planned, regardless of group size, remote attendance, or breakout groups. This is evidenced by all successful cases where 'c' was enabled, which consistently included a presentation in the request. Other attributes like training sessions or meeting type do not independently determine the necessity of the projector.

## MR11-010

The Video conferencing terminal (device 'd') is required whenever remote attendees are present, regardless of other factors like training sessions, presentations, or group size. This is evidenced by multiple cases where 'd' was enabled in scenarios with remote participants (R02, R03, R04, R06, R18, R19, R20), and it was consistently part of the successful final on-list when remote_attendees was true. While other attributes like presentation or breakout groups sometimes influenced device selection, the presence of remote attendees directly triggered 'd' in all observed cases.

## MR11-011

The L1 skill involves enabling device 'e' (Lectern amplification) when a training session includes a presentation, especially in large groups. This device is consistently rewarded (reward=1) across cases with training and presentations, such as R01 and R15, where it was added to the on-list. It is required alongside other devices like 'c' (Projector) and 'd' (Video conferencing terminal) when remote attendees are present. However, 'e' alone is not sufficient; the final readiness depends on the complete set of devices matching the request attributes. Cases like R02 (no presentation) and R19 (no presentation) show 'e' is not required when presentations are absent, despite other conditions. The skill generalizes that 'e' is conditionally required for training sessions with presentations, regardless of remote attendance, and must be paired with devices addressing the specific meeting type (e.g., 'd' for remote access).

## MR11-012

The Shared whiteboard link (device 'f') is required whenever breakout groups are planned. This is evidenced by multiple cases where breakout_groups was true, and enabling 'f' contributed to successful task completion. Across all instances, 'f' was consistently enabled when breakout groups were anticipated, aligning with the policy that devices are enabled based on specific attributes. No other attributes (e.g., remote_attendees, training, or presentation) directly determined 'f's necessity, though breakout_groups was the sole consistent trigger across all successful and failed episodes where 'f' was enabled.
