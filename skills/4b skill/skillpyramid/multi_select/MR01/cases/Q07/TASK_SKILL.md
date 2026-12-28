# Device Selection for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select devices for training sessions based on booking attributes and venue policies using a reusable logic framework.

## Possible Strategies
1. **Training (true)**: Enable devices relevant to training sessions.
2. **Fixed Policies**: Always enable devices required by venue policies (e.g., door occupancy sign).
3. **Attribute Analysis**: Check if other attributes (presentation, remote_attendees, breakout_groups, large_meeting) are true to determine additional devices.

## Retrieved Lessons
- **multi-select-mr01-r17**: Training requires video conferencing terminal (d) for remote attendees, but remote_attendees is false here.
- **device-selection-pattern**: Training sessions require projector (c) for general use.
- **multi-select-mr01-r02**: Door occupancy sign (b) is always required per fixed policy.

## Execution Checklist
1. **Enable Door Occupancy Sign (b)**: Always required per venue policy.
2. **Enable Projector (c)**: Required for training sessions.
3. **Check Other Attributes**: Since presentation is false, remote_attendees is false, breakout_groups is false, and large_meeting is false, no additional devices are needed.
4. **Confirm Devices**: Ensure only required devices are enabled (b and c).
5. **Finalize Setup**: Call `ready()` after enabling all required devices.

## Cautions
- Do not assume devices are required unless proven by attributes or policies.
- Avoid including devices not explicitly required by attributes.
- Respect venue-fixed policies for always-on devices.
- Resolve conflicts by prioritizing attribute rules over fixed policies when applicable.

Current observations and environment feedback always override this skill.