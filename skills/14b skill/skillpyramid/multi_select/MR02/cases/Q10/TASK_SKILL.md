# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions with breakout groups, large meetings, and remote attendees using attribute-based device enablement logic.

## Possible Strategies
1. Enable main lighting (a) for training sessions and large meetings.
2. Enable door occupancy sign (b) for large meetings.
3. Enable video conferencing terminal (d) for remote attendees.
4. Enable lectern amplification (e) for breakout groups.
5. Enable shared whiteboard link (f) for breakout groups.

## Retrieved Lessons
- From multi-select-mr02-r09: Enable device e (Lectern amplification) when breakout_groups is true.
- From multi-select-mr02-r16: Enable device d (Video conferencing terminal) when remote_attendees is true.
- From multi-select-mr02-r13: Enable device f (Shared whiteboard link) when breakout_groups is true.
- From multi-select-mr02-r20: Enable devices a (Main lighting) and b (Door occupancy sign) unconditionally for training with remote attendees.

## Execution Checklist
1. Enable device a (Main lighting) because training is true and large_meeting is true.
2. Enable device b (Door occupancy sign) because large_meeting is true.
3. Enable device d (Video conferencing terminal) because remote_attendees is true.
4. Enable device e (Lectern amplification) because breakout_groups is true.
5. Enable device f (Shared whiteboard link) because breakout_groups is true.
6. Confirm the on-list contains exactly [a, b, d, e, f].
7. Call ready() when the on-list matches the required devices.

## Cautions
- Do not assume device requirements based solely on device names; follow policy rules strictly.
- Verify attribute-device mappings against reference material if available.
- Avoid enabling devices not explicitly required by the policy.
- Ensure no extra devices are enabled beyond a, b, d, e, f.

Current observations and environment feedback always override this skill.