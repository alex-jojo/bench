# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on session attributes (presentation, remote_attendees, large_meeting, breakout_groups, training) using attribute-specific activation rules.

## Possible Strategies
1. Parse session attributes (presentation, remote_attendees, large_meeting, breakout_groups, training)
2. Map attributes to required devices using attribute-based activation rules:
   - presentation → enable projector (c) and lectern amplification (e)
   - large_meeting → enable main lighting (a) and door occupancy sign (b)
   - breakout_groups → enable shared whiteboard link (f)
   - training (with large_meeting=true) → enable main lighting (a) and door occupancy sign (b)
3. Enable each required device exactly once
4. Confirm room readiness with ready() call

## Retrieved Lessons
- From "multi-select-mr11-r08": Training sessions with breakout groups require shared whiteboard link (f) and lectern amplification (e) when presentation is true.
- From "device-configuration-attribute-based": Presentation requires projector (c) and lectern amplification (e); large_meeting requires main lighting (a) and door occupancy sign (b); breakout_groups requires shared whiteboard link (f).
- From "multi-select-mr11-r10": Breakout groups require shared whiteboard link (f); large meetings require main lighting (a) and door occupancy sign (b).

## Execution Checklist
1. Enable device `a` (Main lighting) for large_meeting=true
2. Enable device `b` (Door occupancy sign) for large_meeting=true and training=true
3. Enable device `c` (Projector) for presentation=true
4. Enable device `e` (Lectern amplification) for presentation=true
5. Enable device `f` (Shared whiteboard link) for breakout_groups=true
6. Confirm no devices are enabled based on assumptions about device names (e.g., "lighting" ≠ automatic requirement)
7. Use `ready()` to submit the final on-list

## Cautions
- Do not assume device requirements based solely on device names
- Verify each device against up to two attributes as per policy
- Ensure exactly one ready() call is reserved for final confirmation
- Exclude video conferencing terminal (d), background music (x), and decorative lights (y) as they are not required for this configuration

Current observations and environment feedback always override this skill.