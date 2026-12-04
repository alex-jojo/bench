# Meeting Room Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a presentation meeting with no remote attendees, breakout groups, or training, ensuring only required devices are on.

## Possible Strategies
1. Identify devices required for presentation setup based on booking attributes (presentation: true, others: false)
2. Turn off any non-required devices currently on
3. Confirm readiness when all required devices are on and others are off

## Retrieved Lessons
- From multi-select-mr11-r16: Presentation setup typically requires devices a, b, d when remote_attendees is false
- From multi-select-mr11-r13: Presentation requires device a to be on, and devices x/y to be off (already satisfied)
- From multi-select-mr11-r11: Training/large-meeting attributes not active, so their associated devices (c, f) should be off

## Execution Checklist
1. Verify current on-list: a, b, d, e are on
2. Determine required devices for presentation (a, b, d)
3. Turn off device e (not required for presentation)
4. Ensure devices c, f, x, y are off (not mentioned in current on-list, assume already off)
5. Confirm all required devices (a, b, d) are on
6. Call ready() when configuration matches target

## Cautions
- Device mappings not explicitly defined in this context; assumes standard presentation requirements
- Breakout groups and remote attendees are false, so their associated devices should be off
- If device e is part of a different configuration (e.g., lighting), it may need special handling not covered here

Current observations and environment feedback always override this skill.