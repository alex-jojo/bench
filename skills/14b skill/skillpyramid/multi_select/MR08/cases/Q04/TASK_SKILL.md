# Meeting Room Configuration for Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with breakout groups, presentations, and remote attendees (non-training).

## Possible Strategies
Evaluate device requirements based on attributes: presentation (true), remote_attendees (true), breakout_groups (true), training (false), large_meeting (false). Enable devices according to policy that links them to up to two attributes.

## Retrieved Lessons
- **multi-select-mr08-r12**: Confirmed that video conferencing (d), projector (c), main lighting (a), lectern amplification (e) are required for sessions with remote attendees and presentations. Shared whiteboard link (f) is needed for breakout groups.
- **multi-select-mr08-r06**: Breakout groups require shared whiteboard link (f). Remote attendees require video conferencing (d). Presentation requires projector (c) and lectern amplification (e).
- **multi-select-mr08-r18**: Main lighting (a) is always required. Video conferencing (d) is required for remote attendees. Projector (c) and lectern amplification (e) are required for presentations.

## Execution Checklist
1. **Enable Main lighting (a)** - Required for all sessions (baseline).
2. **Enable Video conferencing terminal (d)** - Required for remote_attendees = true.
3. **Enable Projector (c)** - Required for presentation = true.
4. **Enable Lectern amplification (e)** - Required for presentation = true.
5. **Enable Shared whiteboard link (f)** - Required for breakout_groups = true.
6. **Confirm readiness** - Only after enabling a, c, d, e, f. Avoid enabling Door occupancy sign (b) or other devices.

## Cautions
- Do not assume device requirements based on names alone. Verify against attributes.
- Avoid enabling Door occupancy sign (b) unless large_meeting = true.
- Ensure no extra devices are enabled (e.g., background music x, decorative lights y).
- The policy may require devices based on combinations of attributes (e.g., presentation + remote_attendees).

Current observations and environment feedback always override this skill.