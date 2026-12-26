# Training Room Setup Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions according to the venue's fixed policy, evaluating attribute combinations to determine required devices

## Possible Strategies
Evaluate device requirements using training-specific rules and attribute combinations, enabling each device once before confirming readiness

## Retrieved Lessons
- **enable-video-conferencing-when-remote**: Video conferencing terminal (d) is conditionally required based on remote_attendees status
- **multi-select-mr09-r01**: Main lighting (a) and door occupancy sign (b) are required when large_meeting is true
- **multi-select-mr09-r05**: Main lighting (a), door occupancy sign (b), and lectern amplification (e) are always required for training sessions

## Execution Checklist
1. Check if training is true (confirmed from initial observation)
2. Enable main lighting (a) as it is always required for training sessions
3. Enable door occupancy sign (b) as it is required for training sessions (per r05)
4. Enable lectern amplification (e) as it is always required for training sessions (per r05)
5. Verify remote_attendees is false (confirmed from initial observation)
6. Do not enable video conferencing terminal (d) as remote_attendees is false
7. Do not enable projector (c) as presentation is false
8. Do not enable shared whiteboard link (f) as breakout_groups is false
9. Confirm no other devices are required based on attribute checks
10. Call ready() to confirm room readiness with exact device list

## Cautions
- Do not assume device requirements based on name alone
- Verify all attribute combinations against policy
- Ensure exactly one ready() call at the end
- Avoid enabling devices not explicitly required by the policy

Current observations and environment feedback always override this skill.