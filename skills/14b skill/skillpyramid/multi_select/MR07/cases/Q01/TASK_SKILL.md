# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Handle baseline lighting activation and conditional device configuration for meetings based on booking attributes

## Possible Strategies
1. Enable main lighting as a foundational requirement
2. Evaluate meeting attributes to determine additional device needs
3. Confirm room readiness with exact device match

## Retrieved Lessons
- Main lighting (a) is a foundational requirement for room readiness (from enable-main-lighting-on-room-ready)
- Device activation depends on meeting attributes with potential reuse of base configurations (from meeting-attribute-based-device-configuration)

## Execution Checklist
1. Verify initial device state (all devices should be off)
2. Enable main lighting (device a) using enable_device("a")
3. Evaluate booking attributes:
   - No attributes are active (presentation, remote_attendees, training, large_meeting, breakout_groups are all false)
   - No additional devices are required based on current attributes
4. Confirm room readiness using ready() with only main lighting enabled

## Cautions
- Do not assume device requirements based solely on device names
- Strictly follow policy rules about attribute dependencies
- Avoid enabling devices without explicit triggers from booking attributes
- Ensure exact match of required devices in on-list to avoid task failure

Current observations and environment feedback always override this skill.