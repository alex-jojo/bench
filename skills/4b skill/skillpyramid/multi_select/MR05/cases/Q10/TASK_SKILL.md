# Meeting Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes (breakout groups, presentation, remote attendees) to ensure all required devices are on and others are off.

## Possible Strategies
1. Identify devices required by the booking attributes.
2. Adjust device states to match the policy.
3. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **Breakout groups (true)**: Devices `b` and `d` must be on.
- **Presentation (true)** and **remote attendees (true)**: Devices `a`, `c`, and `f` must be on.
- **Large meeting (false)** and **training (false)**: No additional device requirements.
- Initial on-list: `a, b, c, d, f` (all required devices are already on).

## Execution Checklist
- **Check**: All required devices (`a, b, c, d, f`) are on.
- **Check**: No unnecessary devices are on (e.g., `e` is off).
- **Action**: Call `ready()` if all conditions are met.

## Cautions
- Assume device catalog mappings align with the policy.
- If initial device states conflict with attributes, adjust accordingly.
- The room is already ready if all required devices are on and others are off.