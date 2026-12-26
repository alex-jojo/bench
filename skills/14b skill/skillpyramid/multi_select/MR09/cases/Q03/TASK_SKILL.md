# Meeting Room Breakout Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a meeting with breakout groups and a presentation, ensuring all required devices are enabled without extraneous ones.

## Possible Strategies
1. Enable **main lighting (a)** as a universal requirement.
2. Enable **door occupancy sign (b)** since the meeting is not large.
3. Enable **projector (c)** to support the presentation.
4. Enable **lectern amplification (e)** to facilitate breakout groups.
5. Avoid enabling **video conferencing terminal (d)** as no remote attendees are expected.
6. Do not enable **shared whiteboard link (f)** unless explicitly required by the policy (not confirmed here).

## Retrieved Lessons
- From **multi-select-mr09-r02**: Main lighting (a) is always required. Lectern amplification (e) is required for breakout groups. Door occupancy sign (b) is required when large_meeting is false.
- From **multi-select-mr09-r03**: Projector (c) is required when presentation is true.
- From **multi-select-mr09-r04**: Shared whiteboard link (f) is sometimes enabled for breakout groups, but this is not confirmed in this scenario.

## Execution Checklist
1. Enable device `a` (Main lighting) unconditionally.
2. Enable device `b` (Door occupancy sign) because `large_meeting = false`.
3. Enable device `c` (Projector) because `presentation = true`.
4. Enable device `e` (Lectern amplification) because `breakout_groups = true`.
5. Skip device `d` (Video conferencing terminal) because `remote_attendees = false`.
6. Skip device `f` (Shared whiteboard link) unless explicitly required by the policy (no evidence here).
7. Confirm the on-list contains exactly `[a, b, c, e]` before calling `ready()`.

## Cautions
- Do not assume **shared whiteboard link (f)** is required without explicit policy confirmation.
- Always verify device requirements against the fixed setup policy, not just attribute names.
- Avoid enabling **video conferencing terminal (d)** unless `remote_attendees = true`.

Current observations and environment feedback always override this skill.