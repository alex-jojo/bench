# Setup Meeting Room by Attribute

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configures room devices for meetings using attribute-based device activation when no specific flags are active.

## Possible Strategies
1. Evaluate all devices against attribute flags
2. Enable required devices sequentially
3. Confirm room readiness with final check

## Retrieved Lessons
- Device-enablement-by-attribute: Each device is tied to specific attributes (presentation, remote_attendees, large_meeting, training, breakout_groups)
- Multi-select-mr11-r11: Small meetings with no breakout groups require only basic lighting and occupancy signaling
- Multi-select-mr11-r08: Decorative lights (y) are always required for training sessions, but this case has training=false

## Execution Checklist
- Check all attribute flags: presentation=false, remote_attendees=false, training=false, large_meeting=false, breakout_groups=false
- No devices are required since all attributes are false
- Call ready() with empty on-list

## Cautions
- Avoid enabling devices not explicitly required by attributes
- Do not assume default device states; strictly follow attribute-based policy
- This configuration applies only when all meeting attributes are false

Current observations and environment feedback always override this skill.