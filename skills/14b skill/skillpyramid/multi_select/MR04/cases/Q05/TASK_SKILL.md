# Meeting Room Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Configuration for Remote Meetings (TASK_CLASS)

## Possible Strategies
1. Evaluate booking attributes (remote_attendees, presentation, etc.) against the fixed setup policy.
2. Enable required devices sequentially based on attribute mappings.
3. Confirm readiness only when the on-list matches the required devices.

## Retrieved Lessons
- **multi-select-mr04-r17**: Video conferencing terminal (d) is required for remote_attendees. Shared whiteboard (f) is only required with breakout_groups.
- **multi-select-mr04-r09**: Main lighting (a) is always required regardless of other attributes. Door occupancy sign (b) is not required for small meetings.
- **multi-select-mr04-r20**: Video conferencing terminal (d) is required for remote_attendees. Main lighting (a) is required for large meetings, but this is not applicable here.

## Execution Checklist
1. **Analyze booking attributes**: Confirm remote_attendees is true (current profile).
2. **Map attributes to devices**:
   - Enable **Video conferencing terminal (d)** for remote_attendees.
   - Enable **Main lighting (a)** as a baseline requirement (from r09).
3. **Enable required devices**:
   - Call `enable_device("d")` for remote access.
   - Call `enable_device("a")` for general room readiness.
4. **Confirm readiness**:
   - Call `ready()` only when the on-list contains exactly ["a", "d"].

## Cautions
- Do not assume device requirements based on names alone (e.g., "presentation" ≠ "projector").
- Avoid enabling devices not explicitly required by the current booking attributes (e.g., b, f, e, c, x, y).
- A single episode cannot confirm universal rules; follow the setup policy strictly.

Current observations and environment feedback always override this skill.