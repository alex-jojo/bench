# Device Allocation for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Allocate devices for a large meeting based on venue policy and booking attributes, ensuring optimal setup for the event type and size.

## Possible Strategies
1. Identify devices required for large meetings based on the "large_meeting" attribute.
2. Verify against venue policy and other attributes (presentation, remote_attendees, breakout_groups, training).
3. Enable devices based on the fixed setup policy and attribute requirements.

## Retrieved Lessons
- **device-alloc-attr-based**: Large meetings require main lighting (a) and may include door occupancy sign (b) for wayfinding.
- **multi-select-mr12-r14**: Large meetings require main lighting (a) and door occupancy sign (b) for visibility and logistics.

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for large meetings as per venue policy.
2. **Enable Door Occupancy Sign (b)**: Suggested for wayfinding in large groups, though not explicitly mandated by attributes.
3. **Confirm Room Readiness**: Call `ready()` after enabling required devices.

## Cautions
- Policy may vary; always verify against venue-specific rules.
- Do not enable devices not explicitly required by attributes or policy.
- Ensure the final on-list contains exactly the required devices to avoid failure.

Current observations and environment feedback always override this skill.