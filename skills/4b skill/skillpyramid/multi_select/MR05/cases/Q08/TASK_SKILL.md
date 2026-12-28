# Device Selection for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required devices for a large meeting based on venue policy and booking attributes.

## Possible Strategies
1. Evaluate the "large_meeting" attribute (true) and apply venue-specific policies.
2. Check other attributes (presentation, remote_attendees, training, breakout_groups) to identify additional required devices.
3. Enable devices based on the policy and attribute combinations.
4. Confirm readiness by validating the final on-list contains exactly the required devices.

## Retrieved Lessons
- **Device a (Main lighting)** is required for large meetings (true) and breakout groups (false).
- **Device b (Door occupancy sign)** is required for large meetings (true) and breakout groups (false).
- **Device c (Projector)** is not required as presentation is false.
- **Device f (Shared whiteboard link)** is not required as breakout_groups is false.
- **Devices d, e, x, y** are not required based on the attributes.

## Execution Checklist
1. **Enable device a (Main lighting)**: Required for large meetings.
2. **Enable device b (Door occupancy sign)**: Required for large meetings.
3. **Call ready()**: Confirm the on-list contains exactly the required devices.

## Cautions
- Avoid enabling devices not explicitly required by attributes or policy.
- Ensure no extra devices are included beyond those necessary for the booking.
- Current observations and environment feedback always override this skill.