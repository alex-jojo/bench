# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with remote attendees, large groups, and breakout groups using attribute-based conditional evaluation.

## Possible Strategies
1. Identify required devices based on meeting attributes (remote_attendees, training, breakout_groups, large_meeting)
2. Enable each required device exactly once
3. Confirm readiness with ready() call after all required devices are enabled

## Retrieved Lessons
- **device-configuration-logic**: Requires evaluating device requirements based on meeting attributes rather than assuming based on device names.
- **multi-select-mr01-r16**: Confirms video conferencing terminal (d), door occupancy sign (b), and lectern amplification (e) are required for training with remote attendees and large groups.
- **multi-select-mr01-r17**: Indicates shared whiteboard link (f) is required when breakout_groups is true.
- **meeting-device-configuration-policy**: Emphasizes exact matches for required devices and avoiding assumptions about device requirements.

## Execution Checklist
1. **Enable video conferencing terminal (d)** for remote_attendees = true
2. **Enable door occupancy sign (b)** for large_meeting = true
3. **Enable lectern amplification (e)** for training = true
4. **Enable shared whiteboard link (f)** for breakout_groups = true
5. Confirm no extra devices are enabled (e.g., avoid background music x, decorative lights y, etc.)
6. Call ready() only when the on-list contains exactly [b, d, e, f]

## Cautions
- Do not assume device requirements based solely on device names matching meeting attributes
- Follow the fixed setup policy which may differ from intuitive expectations
- Ensure exact matches for required devices (no extra or missing devices)
- Verify device requirements through attribute combinations rather than isolated attributes

Current observations and environment feedback always override this skill.