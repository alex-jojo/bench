# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on session attributes (presentation, remote_attendees, large_meeting, breakout_groups, training) using attribute-specific activation rules derived from historical records.

## Possible Strategies
1. Parse session attributes from booking profile (breakout_groups=true, large_meeting=true, presentation=true, remote_attendees=true, training=true).
2. Map attributes to required devices:
   - large_meeting → enable main lighting (a) and door occupancy sign (b)
   - presentation → enable projector (c) and lectern amplification (e)
   - remote_attendees → enable video conferencing terminal (d)
   - breakout_groups → enable shared whiteboard link (f)
3. Enable each required device exactly once in any order.
4. Confirm room readiness with final ready() call.

## Retrieved Lessons
- From **device-configuration-attribute-based**: Presentation requires projector (c) and lectern amplification (e). Large meetings require main lighting (a) and door occupancy sign (b). Breakout groups require shared whiteboard link (f). Remote attendees require video conferencing terminal (d).
- From **multi-select-mr11-r19**: Training with remote attendees and presentation requires video conferencing (d) and projection (c). Confirmed that shared whiteboard (f) may be required for breakout groups.
- From **multi-select-mr11-r10**: Training with breakout groups and presentation requires shared whiteboard (f) and main lighting (a). Door occupancy sign (b) is required for training sessions.

## Execution Checklist
1. Enable main lighting (a) for large_meeting=true.
2. Enable door occupancy sign (b) for large_meeting=true and training=true.
3. Enable projector (c) for presentation=true.
4. Enable video conferencing terminal (d) for remote_attendees=true.
5. Enable lectern amplification (e) for presentation=true.
6. Enable shared whiteboard link (f) for breakout_groups=true.
7. Confirm the on-list contains exactly [a, b, c, d, e, f].
8. Call ready() to submit the final configuration.

## Cautions
- Do not assume device requirements based solely on device names (e.g., "lighting" ≠ automatic requirement).
- Each device may be required by at most two attributes (e.g., a is required by large_meeting and training).
- Historical records show training bookings start with all devices off.
- Conflicts between historical records (e.g., e being rewarded in some cases but not others) should be resolved using attribute-based rules from device-configuration-attribute-based.

Current observations and environment feedback always override this skill.