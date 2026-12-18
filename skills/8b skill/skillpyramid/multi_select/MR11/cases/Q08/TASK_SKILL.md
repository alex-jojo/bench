# Setup Large Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for large in-person meetings without remote attendees or breakout groups using attribute-based device activation.

## Possible Strategies
1. Enable main lighting (a) for large meetings
2. Activate door occupancy sign (b) for large gatherings
3. Confirm room readiness with final check

## Retrieved Lessons
- **device-enablement-by-attribute**: Large meetings require main lighting (a) and door occupancy sign (b)
- **multi-select-mr11-r07**: Large meetings without breakout groups require basic lighting and occupancy indicators
- **multi-select-mr11-r17**: Large in-person meetings without presentations or remote attendees need minimal equipment

## Execution Checklist
1. **Enable main lighting (a)** - Required for large meetings (large_meeting = true)
2. **Enable door occupancy sign (b)** - Required for large gatherings (large_meeting = true)
3. **Confirm room readiness** - Call ready() after enabling all required devices

## Cautions
- Avoid enabling devices for unused attributes (e.g., projector for non-presentations)
- Verify all enabled devices match the large_meeting attribute requirements
- Do not assume device needs from attribute names; strictly follow the fixed setup policy

Current observations and environment feedback always override this skill.